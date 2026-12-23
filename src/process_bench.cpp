// Linux child accounting without inheriting the Python driver's resident-set high-water mark.
#include <spawn.h>
#include <sys/resource.h>
#include <sys/wait.h>
#include <unistd.h>

#include <cerrno>
#include <chrono>
#include <cstdio>
#include <exception>
#include <print>

namespace {

int measure(int argc, char **argv)
{
	if (argc < 2) {
		std::fputs("usage: weld_process_bench <command> [args...]\n", stderr);
		return 2;
	}
	pid_t child = 0;
	const auto start = std::chrono::steady_clock::now();
	const int error = posix_spawnp(&child, argv[1], nullptr, nullptr, argv + 1, environ);
	if (error != 0) {
		errno = error;
		std::perror("posix_spawnp");
		return 127;
	}
	int status = 0;
	rusage usage{};
	while (wait4(child, &status, 0, &usage) < 0) {
		if (errno != EINTR) {
			std::perror("wait4");
			return 127;
		}
	}
	const double elapsed = std::chrono::duration<double>(std::chrono::steady_clock::now() - start).count();
	const double user_s =
		static_cast<double>(usage.ru_utime.tv_sec) + (static_cast<double>(usage.ru_utime.tv_usec) / 1'000'000);
	const double sys_s =
		static_cast<double>(usage.ru_stime.tv_sec) + (static_cast<double>(usage.ru_stime.tv_usec) / 1'000'000);
	const double cpu = user_s + sys_s;
	std::println(stderr,
		     "\nWELD_BENCH_USAGE="
		     R"({{"elapsed_s":{:.9f},"cpu_s":{:.9f},"user_s":{:.9f},"sys_s":{:.9f},"peak_bytes":{},)"
		     R"("minor_faults":{},"major_faults":{},"voluntary_switches":{},"involuntary_switches":{},)"
		     R"("inblock":{},"oublock":{}}})",
		     elapsed, cpu, user_s, sys_s, static_cast<long long>(usage.ru_maxrss) * 1024, usage.ru_minflt,
		     usage.ru_majflt, usage.ru_nvcsw, usage.ru_nivcsw, usage.ru_inblock, usage.ru_oublock);
	return WIFEXITED(status) ? WEXITSTATUS(status) : 128 + WTERMSIG(status);
}

} // namespace

int main(int argc, char **argv)
{
	try {
		return measure(argc, argv);
	} catch (const std::exception &error) {
		std::fputs(error.what(), stderr);
		std::fputs("\n", stderr);
		return 127;
	}
}
