//! In-process bidiff measurements. File and memory apply both include base and result hashes.

use std::{
    env,
    error::Error,
    fs,
    io::{self, Write},
    ops::Deref,
    path::Path,
    time::Instant,
};

// Match the pinned CLI's allocator; report the persistent Rayon pool separately from CLI startup.
#[global_allocator]
static GLOBAL: mimalloc::MiMalloc = mimalloc::MiMalloc;

enum Input {
    Empty,
    Mapped(memmap2::Mmap),
}

impl Deref for Input {
    type Target = [u8];
    fn deref(&self) -> &[u8] {
        match self {
            Self::Empty => &[],
            Self::Mapped(map) => map,
        }
    }
}

fn mapped(path: &Path) -> io::Result<Input> {
    let file = fs::File::open(path)?;
    if file.metadata()?.len() == 0 {
        return Ok(Input::Empty);
    }
    // Benchmark inputs are immutable for the duration of a run.
    unsafe { memmap2::Mmap::map(&file).map(Input::Mapped) }
}

fn verify(old: &[u8], new: &[u8], data: &[u8]) -> Result<(), Box<dyn Error>> {
    let patch = bidiff::patch::read_patch(data)?;
    let mut output = vec![0; new.len()];
    patch.verify_base(old)?.apply_to_slice(&mut output)?;
    if output != new {
        return Err("diff did not reconstruct the expected new file".into());
    }
    Ok(())
}

fn diff(paths: &[String], runs: usize, threads: usize, max: bool) -> Result<(), Box<dyn Error>> {
    let old = fs::read(&paths[0])?;
    let new = fs::read(&paths[1])?;
    let parameters = bidiff::DiffParams::with_threads(32, Some(1 << 20), Some(threads))
        .map_err(io::Error::other)?;
    let mut file_ms = Vec::new();
    let mut memory_ms = Vec::new();
    let mut file_bytes = Vec::new();
    let mut memory_bytes = Vec::new();
    for round in 0..runs {
        for member in 0..2 {
            if (round + member) % 2 == 0 {
                let start = Instant::now();
                let mut patch = Vec::new();
                bidiff::simple_diff_chunked_with_params(
                    &old,
                    &new,
                    &mut patch,
                    &parameters,
                    if max { 22 } else { 3 },
                )?;
                memory_ms.push(start.elapsed().as_secs_f64() * 1000.0);
                verify(&old, &new, &patch)?;
                memory_bytes.push(patch.len());
            } else {
                let directory = tempfile::tempdir_in(Path::new(&paths[2]))?;
                let destination = directory.path().join("patch");
                let start = Instant::now();
                {
                    let old_map = mapped(Path::new(&paths[0]))?;
                    let new_map = mapped(Path::new(&paths[1]))?;
                    #[cfg(unix)]
                    {
                        if let Input::Mapped(map) = &old_map {
                            map.advise(memmap2::Advice::Random).ok();
                        }
                        if let Input::Mapped(map) = &new_map {
                            map.advise(memmap2::Advice::Sequential).ok();
                        }
                    }
                    let mut output = io::BufWriter::new(
                        fs::OpenOptions::new()
                            .write(true)
                            .create_new(true)
                            .open(&destination)?,
                    );
                    bidiff::simple_diff_chunked_with_params(
                        &old_map,
                        &new_map,
                        &mut output,
                        &parameters,
                        if max { 22 } else { 3 },
                    )?;
                    output.flush()?;
                }
                file_ms.push(start.elapsed().as_secs_f64() * 1000.0);
                let patch = fs::read(destination)?;
                verify(&old, &new, &patch)?;
                file_bytes.push(patch.len());
            }
        }
    }
    println!(
        "{{\"runs\":{runs},\"rayon_pool_threads\":{},\"cache_policy\":\"warm\",\"self_check_timed\":false,\"max\":{max},\"file_ms\":{:?},\"memory_ms\":{:?},\"file_patch_bytes\":{:?},\"memory_patch_bytes\":{:?}}}",
        rayon::current_num_threads(),
        file_ms,
        memory_ms,
        file_bytes,
        memory_bytes
    );
    Ok(())
}

fn main() -> Result<(), Box<dyn Error>> {
    let mut runs = 21usize;
    let mut threads = 1usize;
    let mut generate = false;
    let mut max = false;
    let mut paths = Vec::new();
    let mut arguments = env::args().skip(1);
    while let Some(argument) = arguments.next() {
        match argument.as_str() {
            "--runs" => runs = arguments.next().ok_or("missing runs")?.parse()?,
            "--threads" => threads = arguments.next().ok_or("missing threads")?.parse()?,
            "--diff" => generate = true,
            "--max" => max = true,
            _ => paths.push(argument),
        }
    }
    if paths.len() != 3 || runs == 0 || threads == 0 {
        return Err("usage: weld-bidiff-bench [--runs N] [--threads N] [--diff [--max]] <old> <new> <patch or diff output directory>".into());
    }
    rayon::ThreadPoolBuilder::new()
        .num_threads(threads)
        .build_global()?;
    if generate {
        return diff(&paths, runs, threads, max);
    }
    let old = fs::read(&paths[0])?;
    let new = fs::read(&paths[1])?;
    let patch_data = fs::read(&paths[2])?;
    // Parsing stays inside each measured apply, as in weld_apply_bench.
    let mut memory_ms = Vec::new();
    let mut file_ms = Vec::new();
    for round in 0..runs {
        for member in 0..2 {
            if (round + member) % 2 == 0 {
                let start = Instant::now();
                let patch = bidiff::patch::read_patch(&patch_data)?;
                let base = patch.verify_base(&old)?;
                let mut output = vec![0u8; new.len()];
                base.apply_to_slice(&mut output)?;
                memory_ms.push(start.elapsed().as_secs_f64() * 1000.0);
                if output != new {
                    return Err("incorrect memory output".into());
                }
            } else {
                // Directory setup and result comparison/cleanup are outside timing. File creation, mapping,
                // parsing, both hashes and closing are inside. The output is fresh on every invocation.
                let directory =
                    tempfile::tempdir_in(Path::new(&paths[2]).parent().unwrap_or(Path::new(".")))?;
                let destination = directory.path().join("result");
                let start = Instant::now();
                {
                    let old_map = mapped(Path::new(&paths[0]))?;
                    let patch_map = mapped(Path::new(&paths[2]))?;
                    let patch = bidiff::patch::read_patch(&patch_map)?;
                    let base = patch.verify_base(&old_map)?;
                    let output = fs::OpenOptions::new()
                        .read(true)
                        .write(true)
                        .create_new(true)
                        .open(&destination)?;
                    base.apply_to_file(&output)?;
                }
                file_ms.push(start.elapsed().as_secs_f64() * 1000.0);
                if fs::read(destination)? != new {
                    return Err("incorrect file output".into());
                }
            }
        }
    }
    println!(
        "{{\"runs\":{runs},\"rayon_pool_threads\":{},\"cache_policy\":\"warm\",\"patch_bytes\":{},\"file_ms\":{:?},\"memory_ms\":{:?}}}",
        rayon::current_num_threads(),
        patch_data.len(),
        file_ms,
        memory_ms
    );
    Ok(())
}
