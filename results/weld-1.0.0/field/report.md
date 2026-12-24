Paired elapsed-time ratios (weld / competitor), by measurement window. CI: paired bootstrap 95%; dispersion: median absolute deviation. CLI timings include process start.

| pair | comparison | window | rounds | median ratio | MAD | 95% CI |
|---|---|---:|---:|---:|---:|---|
| linux-6.6-6.7 | diff_t20 | 1 | 3 | 0.222 | 0.006 | 0.216-0.258 |
| linux-6.6-6.7 | diff_weld-fast_t20 | 1 | 3 | 4.331 | 0.071 | 4.260-4.964 |
| linux-6.6-6.7 | diff_weld-max_t20 | 1 | 3 | 0.344 | 0.006 | 0.327-0.350 |
| linux-6.6-6.7 | diff_hdiffz-fast_t20 | 1 | 3 | 0.642 | 0.082 | 0.560-0.756 |
| linux-6.6-6.7 | diff_hdiffz-max_t20 | 1 | 3 | 0.268 | 0.009 | 0.259-0.306 |
| linux-6.6-6.7 | diff_bidiff_t20 | 1 | 3 | 1.977 | 0.080 | 1.897-2.278 |
| linux-6.6-6.7 | diff_bidiff-max_t20 | 1 | 3 | 0.142 | 0.004 | 0.139-0.164 |
| linux-6.6-6.7 | apply | 1 | 3 | 0.263 | 0.010 | 0.253-0.332 |
| linux-6.6-6.7 | apply_hpatch_t2 | 1 | 3 | 0.255 | 0.015 | 0.240-0.329 |
| linux-6.6-6.7 | apply_hpatch_t3 | 1 | 3 | 0.260 | 0.005 | 0.255-0.335 |
| linux-6.6-6.7 | apply_hpatch_t4 | 1 | 3 | 0.257 | 0.005 | 0.252-0.329 |
| linux-6.6-6.7 | apply_hpatch_t5 | 1 | 3 | 0.258 | 0.006 | 0.252-0.319 |
| linux-6.6-6.7 | apply_weld-fast | 1 | 3 | 1.014 | 0.012 | 1.002-1.294 |
| linux-6.6-6.7 | apply_weld-max | 1 | 3 | 0.987 | 0.004 | 0.982-1.241 |
| linux-6.6-6.7 | apply_weld-mem | 1 | 3 | 0.203 | 0.001 | 0.203-0.265 |
| linux-6.6-6.7 | apply_hdiffz-fast | 1 | 3 | 0.296 | 0.001 | 0.295-0.384 |
| linux-6.6-6.7 | apply_hdiffz-max | 1 | 3 | 0.242 | 0.002 | 0.240-0.296 |
| linux-6.6-6.7 | apply_bidiff_t1 | 1 | 3 | 0.189 | 0.001 | 0.189-0.236 |
| linux-6.6-6.7 | apply_bidiff-max_t1 | 1 | 3 | 0.190 | 0.001 | 0.189-0.247 |
| linux-6.6-6.7 | apply_bidiff_t20 | 1 | 3 | 0.642 | 0.030 | 0.611-0.808 |
| linux-6.6-6.7 | apply_bidiff-max_t20 | 1 | 3 | 0.639 | 0.041 | 0.598-0.838 |
| llvm-9.0.0-9.0.1 | diff_t20 | 1 | 3 | 0.277 | 0.004 | 0.272-0.285 |
| llvm-9.0.0-9.0.1 | diff_weld-fast_t20 | 1 | 3 | 4.645 | 0.104 | 4.541-4.830 |
| llvm-9.0.0-9.0.1 | diff_weld-max_t20 | 1 | 3 | 0.312 | 0.003 | 0.299-0.316 |
| llvm-9.0.0-9.0.1 | diff_hdiffz-fast_t20 | 1 | 3 | 0.486 | 0.010 | 0.467-0.496 |
| llvm-9.0.0-9.0.1 | diff_hdiffz-max_t20 | 1 | 3 | 0.333 | 0.007 | 0.326-0.343 |
| llvm-9.0.0-9.0.1 | diff_bidiff_t20 | 1 | 3 | 2.439 | 0.074 | 2.365-2.531 |
| llvm-9.0.0-9.0.1 | diff_bidiff-max_t20 | 1 | 3 | 0.035 | 0.001 | 0.034-0.036 |
| llvm-9.0.0-9.0.1 | apply | 1 | 3 | 0.305 | 0.001 | 0.304-0.308 |
| llvm-9.0.0-9.0.1 | apply_hpatch_t2 | 1 | 3 | 0.294 | 0.001 | 0.293-0.301 |
| llvm-9.0.0-9.0.1 | apply_hpatch_t3 | 1 | 3 | 0.299 | 0.005 | 0.292-0.304 |
| llvm-9.0.0-9.0.1 | apply_hpatch_t4 | 1 | 3 | 0.299 | 0.003 | 0.297-0.305 |
| llvm-9.0.0-9.0.1 | apply_hpatch_t5 | 1 | 3 | 0.289 | 0.005 | 0.284-0.299 |
| llvm-9.0.0-9.0.1 | apply_weld-fast | 1 | 3 | 1.006 | 0.007 | 0.987-1.013 |
| llvm-9.0.0-9.0.1 | apply_weld-max | 1 | 3 | 1.022 | 0.015 | 1.007-1.053 |
| llvm-9.0.0-9.0.1 | apply_weld-mem | 1 | 3 | 0.202 | 0.002 | 0.200-0.206 |
| llvm-9.0.0-9.0.1 | apply_hdiffz-fast | 1 | 3 | 0.323 | 0.000 | 0.317-0.323 |
| llvm-9.0.0-9.0.1 | apply_hdiffz-max | 1 | 3 | 0.291 | 0.002 | 0.287-0.293 |
| llvm-9.0.0-9.0.1 | apply_bidiff_t1 | 1 | 3 | 0.204 | 0.000 | 0.200-0.204 |
| llvm-9.0.0-9.0.1 | apply_bidiff-max_t1 | 1 | 3 | 0.203 | 0.001 | 0.202-0.211 |
| llvm-9.0.0-9.0.1 | apply_bidiff_t20 | 1 | 3 | 0.616 | 0.006 | 0.610-0.642 |
| llvm-9.0.0-9.0.1 | apply_bidiff-max_t20 | 1 | 3 | 0.643 | 0.011 | 0.608-0.655 |
| wordpress-5.3.1-5.3.2 | diff_t20 | 1 | 3 | 0.338 | 0.017 | 0.306-0.355 |
| wordpress-5.3.1-5.3.2 | diff_weld-fast_t20 | 1 | 3 | 1.330 | 0.010 | 1.320-1.341 |
| wordpress-5.3.1-5.3.2 | diff_weld-max_t20 | 1 | 3 | 0.632 | 0.004 | 0.628-0.643 |
| wordpress-5.3.1-5.3.2 | diff_hdiffz-fast_t20 | 1 | 3 | 0.609 | 0.002 | 0.607-0.618 |
| wordpress-5.3.1-5.3.2 | diff_hdiffz-max_t20 | 1 | 3 | 0.376 | 0.004 | 0.365-0.380 |
| wordpress-5.3.1-5.3.2 | diff_bidiff_t20 | 1 | 3 | 0.846 | 0.002 | 0.845-0.863 |
| wordpress-5.3.1-5.3.2 | diff_bidiff-max_t20 | 1 | 3 | 0.345 | 0.002 | 0.343-0.352 |
| wordpress-5.3.1-5.3.2 | apply | 1 | 3 | 0.596 | 0.009 | 0.587-0.612 |
| wordpress-5.3.1-5.3.2 | apply_hpatch_t2 | 1 | 3 | 0.615 | 0.012 | 0.552-0.626 |
| wordpress-5.3.1-5.3.2 | apply_hpatch_t3 | 1 | 3 | 0.620 | 0.029 | 0.589-0.648 |
| wordpress-5.3.1-5.3.2 | apply_hpatch_t4 | 1 | 3 | 0.586 | 0.011 | 0.575-0.659 |
| wordpress-5.3.1-5.3.2 | apply_hpatch_t5 | 1 | 3 | 0.571 | 0.013 | 0.559-0.609 |
| wordpress-5.3.1-5.3.2 | apply_weld-fast | 1 | 3 | 1.017 | 0.012 | 1.006-1.033 |
| wordpress-5.3.1-5.3.2 | apply_weld-max | 1 | 3 | 0.997 | 0.001 | 0.981-0.998 |
| wordpress-5.3.1-5.3.2 | apply_weld-mem | 1 | 3 | 1.002 | 0.022 | 0.862-1.024 |
| wordpress-5.3.1-5.3.2 | apply_hdiffz-fast | 1 | 3 | 0.603 | 0.003 | 0.599-0.623 |
| wordpress-5.3.1-5.3.2 | apply_hdiffz-max | 1 | 3 | 0.590 | 0.027 | 0.563-0.618 |
| wordpress-5.3.1-5.3.2 | apply_bidiff_t1 | 1 | 3 | 0.327 | 0.004 | 0.310-0.330 |
| wordpress-5.3.1-5.3.2 | apply_bidiff-max_t1 | 1 | 3 | 0.324 | 0.001 | 0.323-0.332 |
| wordpress-5.3.1-5.3.2 | apply_bidiff_t20 | 1 | 3 | 0.656 | 0.021 | 0.620-0.676 |
| wordpress-5.3.1-5.3.2 | apply_bidiff-max_t20 | 1 | 3 | 0.656 | 0.005 | 0.650-0.661 |
| zstd-1.4.2-1.4.3 | diff_t20 | 1 | 3 | 0.657 | 0.003 | 0.585-0.660 |
| zstd-1.4.2-1.4.3 | diff_weld-fast_t20 | 1 | 3 | 1.782 | 0.194 | 1.569-1.975 |
| zstd-1.4.2-1.4.3 | diff_weld-max_t20 | 1 | 3 | 0.518 | 0.013 | 0.505-0.533 |
| zstd-1.4.2-1.4.3 | diff_hdiffz-fast_t20 | 1 | 3 | 1.051 | 0.036 | 0.809-1.088 |
| zstd-1.4.2-1.4.3 | diff_hdiffz-max_t20 | 1 | 3 | 0.673 | 0.047 | 0.626-0.734 |
| zstd-1.4.2-1.4.3 | diff_bidiff_t20 | 1 | 3 | 1.366 | 0.069 | 1.242-1.435 |
| zstd-1.4.2-1.4.3 | diff_bidiff-max_t20 | 1 | 3 | 0.281 | 0.006 | 0.275-0.287 |
| zstd-1.4.2-1.4.3 | apply | 1 | 3 | 0.875 | 0.042 | 0.832-0.918 |
| zstd-1.4.2-1.4.3 | apply_hpatch_t2 | 1 | 3 | 0.978 | 0.027 | 0.715-1.005 |
| zstd-1.4.2-1.4.3 | apply_hpatch_t3 | 1 | 3 | 0.918 | 0.021 | 0.769-0.939 |
| zstd-1.4.2-1.4.3 | apply_hpatch_t4 | 1 | 3 | 0.958 | 0.140 | 0.813-1.098 |
| zstd-1.4.2-1.4.3 | apply_hpatch_t5 | 1 | 3 | 1.009 | 0.034 | 0.820-1.043 |
| zstd-1.4.2-1.4.3 | apply_weld-fast | 1 | 3 | 0.995 | 0.024 | 0.961-1.019 |
| zstd-1.4.2-1.4.3 | apply_weld-max | 1 | 3 | 0.920 | 0.030 | 0.889-0.966 |
| zstd-1.4.2-1.4.3 | apply_weld-mem | 1 | 3 | 0.983 | 0.063 | 0.894-1.045 |
| zstd-1.4.2-1.4.3 | apply_hdiffz-fast | 1 | 3 | 0.943 | 0.066 | 0.877-1.033 |
| zstd-1.4.2-1.4.3 | apply_hdiffz-max | 1 | 3 | 0.881 | 0.016 | 0.786-0.896 |
| zstd-1.4.2-1.4.3 | apply_bidiff_t1 | 1 | 3 | 0.613 | 0.040 | 0.539-0.652 |
| zstd-1.4.2-1.4.3 | apply_bidiff-max_t1 | 1 | 3 | 0.595 | 0.023 | 0.572-0.623 |
| zstd-1.4.2-1.4.3 | apply_bidiff_t20 | 1 | 3 | 0.680 | 0.005 | 0.675-0.730 |
| zstd-1.4.2-1.4.3 | apply_bidiff-max_t20 | 1 | 3 | 0.773 | 0.006 | 0.719-0.778 |
| wine-4.18-4.19 | diff_t20 | 1 | 3 | 0.271 | 0.005 | 0.264-0.276 |
| wine-4.18-4.19 | diff_weld-fast_t20 | 1 | 3 | 2.352 | 0.089 | 2.242-2.440 |
| wine-4.18-4.19 | diff_weld-max_t20 | 1 | 3 | 0.368 | 0.016 | 0.345-0.385 |
| wine-4.18-4.19 | diff_hdiffz-fast_t20 | 1 | 3 | 0.505 | 0.023 | 0.482-0.528 |
| wine-4.18-4.19 | diff_hdiffz-max_t20 | 1 | 3 | 0.341 | 0.012 | 0.329-0.357 |
| wine-4.18-4.19 | diff_bidiff_t20 | 1 | 3 | 1.292 | 0.067 | 1.222-1.359 |
| wine-4.18-4.19 | diff_bidiff-max_t20 | 1 | 3 | 0.190 | 0.009 | 0.181-0.200 |
| wine-4.18-4.19 | apply | 1 | 3 | 0.417 | 0.008 | 0.392-0.425 |
| wine-4.18-4.19 | apply_hpatch_t2 | 1 | 3 | 0.386 | 0.011 | 0.374-0.397 |
| wine-4.18-4.19 | apply_hpatch_t3 | 1 | 3 | 0.388 | 0.005 | 0.383-0.404 |
| wine-4.18-4.19 | apply_hpatch_t4 | 1 | 3 | 0.386 | 0.002 | 0.384-0.390 |
| wine-4.18-4.19 | apply_hpatch_t5 | 1 | 3 | 0.391 | 0.011 | 0.380-0.407 |
| wine-4.18-4.19 | apply_weld-fast | 1 | 3 | 1.008 | 0.010 | 0.998-1.045 |
| wine-4.18-4.19 | apply_weld-max | 1 | 3 | 0.984 | 0.017 | 0.967-1.001 |
| wine-4.18-4.19 | apply_weld-mem | 1 | 3 | 0.994 | 0.021 | 0.961-1.015 |
| wine-4.18-4.19 | apply_hdiffz-fast | 1 | 3 | 0.404 | 0.009 | 0.395-0.412 |
| wine-4.18-4.19 | apply_hdiffz-max | 1 | 3 | 0.400 | 0.001 | 0.393-0.401 |
| wine-4.18-4.19 | apply_bidiff_t1 | 1 | 3 | 0.224 | 0.004 | 0.220-0.230 |
| wine-4.18-4.19 | apply_bidiff-max_t1 | 1 | 3 | 0.224 | 0.003 | 0.221-0.232 |
| wine-4.18-4.19 | apply_bidiff_t20 | 1 | 3 | 0.636 | 0.022 | 0.615-0.683 |
| wine-4.18-4.19 | apply_bidiff-max_t20 | 1 | 3 | 0.663 | 0.010 | 0.653-0.683 |
| firefox-71b11-71b12 | diff_t20 | 1 | 3 | 0.301 | 0.002 | 0.290-0.303 |
| firefox-71b11-71b12 | diff_weld-fast_t20 | 1 | 3 | 10.432 | 0.078 | 10.354-11.110 |
| firefox-71b11-71b12 | diff_weld-max_t20 | 1 | 3 | 0.283 | 0.003 | 0.275-0.287 |
| firefox-71b11-71b12 | diff_hdiffz-fast_t20 | 1 | 3 | 1.753 | 0.002 | 1.751-1.784 |
| firefox-71b11-71b12 | diff_hdiffz-max_t20 | 1 | 3 | 0.337 | 0.003 | 0.330-0.340 |
| firefox-71b11-71b12 | diff_bidiff_t20 | 1 | 3 | 6.281 | 0.074 | 6.207-6.622 |
| firefox-71b11-71b12 | diff_bidiff-max_t20 | 1 | 3 | 0.086 | 0.001 | 0.084-0.087 |
| firefox-71b11-71b12 | apply | 1 | 3 | 0.486 | 0.012 | 0.474-0.503 |
| firefox-71b11-71b12 | apply_hpatch_t2 | 1 | 3 | 0.473 | 0.005 | 0.469-0.486 |
| firefox-71b11-71b12 | apply_hpatch_t3 | 1 | 3 | 0.474 | 0.007 | 0.463-0.481 |
| firefox-71b11-71b12 | apply_hpatch_t4 | 1 | 3 | 0.471 | 0.002 | 0.469-0.485 |
| firefox-71b11-71b12 | apply_hpatch_t5 | 1 | 3 | 0.461 | 0.019 | 0.432-0.481 |
| firefox-71b11-71b12 | apply_weld-fast | 1 | 3 | 2.163 | 0.037 | 2.126-2.233 |
| firefox-71b11-71b12 | apply_weld-max | 1 | 3 | 0.943 | 0.001 | 0.942-0.982 |
| firefox-71b11-71b12 | apply_weld-mem | 1 | 3 | 0.457 | 0.001 | 0.456-0.473 |
| firefox-71b11-71b12 | apply_hdiffz-fast | 1 | 3 | 0.444 | 0.002 | 0.442-0.453 |
| firefox-71b11-71b12 | apply_hdiffz-max | 1 | 3 | 0.232 | 0.001 | 0.230-0.243 |
| firefox-71b11-71b12 | apply_bidiff_t1 | 1 | 3 | 0.425 | 0.006 | 0.419-0.431 |
| firefox-71b11-71b12 | apply_bidiff-max_t1 | 1 | 3 | 0.456 | 0.003 | 0.448-0.459 |
| firefox-71b11-71b12 | apply_bidiff_t20 | 1 | 3 | 1.537 | 0.002 | 1.535-1.586 |
| firefox-71b11-71b12 | apply_bidiff-max_t20 | 1 | 3 | 1.583 | 0.002 | 1.536-1.586 |
| chrome-linux-120 | diff_t20 | 1 | 3 | 0.159 | 0.001 | 0.158-0.160 |
| chrome-linux-120 | diff_weld-fast_t20 | 1 | 3 | 9.106 | 0.011 | 9.092-9.117 |
| chrome-linux-120 | diff_weld-max_t20 | 1 | 3 | 0.350 | 0.000 | 0.348-0.351 |
| chrome-linux-120 | diff_hdiffz-fast_t20 | 1 | 3 | 1.404 | 0.003 | 1.402-1.415 |
| chrome-linux-120 | diff_hdiffz-max_t20 | 1 | 3 | 0.178 | 0.001 | 0.147-0.178 |
| chrome-linux-120 | diff_bidiff_t20 | 1 | 3 | 4.691 | 0.006 | 3.283-4.697 |
| chrome-linux-120 | diff_bidiff-max_t20 | 1 | 3 | 0.062 | 0.000 | 0.053-0.062 |
| chrome-linux-120 | apply | 1 | 3 | 0.387 | 0.003 | 0.377-0.390 |
| chrome-linux-120 | apply_hpatch_t2 | 1 | 3 | 0.378 | 0.003 | 0.375-0.386 |
| chrome-linux-120 | apply_hpatch_t3 | 1 | 3 | 0.381 | 0.006 | 0.368-0.386 |
| chrome-linux-120 | apply_hpatch_t4 | 1 | 3 | 0.380 | 0.001 | 0.379-0.381 |
| chrome-linux-120 | apply_hpatch_t5 | 1 | 3 | 0.382 | 0.004 | 0.378-0.388 |
| chrome-linux-120 | apply_weld-fast | 1 | 3 | 2.729 | 0.007 | 2.685-2.737 |
| chrome-linux-120 | apply_weld-max | 1 | 3 | 0.932 | 0.002 | 0.929-0.934 |
| chrome-linux-120 | apply_weld-mem | 1 | 3 | 0.487 | 0.001 | 0.486-0.500 |
| chrome-linux-120 | apply_hdiffz-fast | 1 | 3 | 0.436 | 0.004 | 0.432-0.445 |
| chrome-linux-120 | apply_hdiffz-max | 1 | 3 | 0.165 | 0.001 | 0.164-0.166 |
| chrome-linux-120 | apply_bidiff_t1 | 1 | 3 | 0.473 | 0.001 | 0.470-0.474 |
| chrome-linux-120 | apply_bidiff-max_t1 | 1 | 3 | 0.506 | 0.004 | 0.503-0.517 |
| chrome-linux-120 | apply_bidiff_t20 | 1 | 3 | 1.978 | 0.014 | 1.952-1.992 |
| chrome-linux-120 | apply_bidiff-max_t20 | 1 | 3 | 1.969 | 0.058 | 1.912-2.037 |
| chrome-dll-120 | diff_t20 | 1 | 3 | 0.177 | 0.000 | 0.147-0.177 |
| chrome-dll-120 | diff_weld-fast_t20 | 1 | 3 | 9.612 | 0.148 | 8.425-9.760 |
| chrome-dll-120 | diff_weld-max_t20 | 1 | 3 | 0.495 | 0.000 | 0.495-0.499 |
| chrome-dll-120 | diff_hdiffz-fast_t20 | 1 | 3 | 1.269 | 0.004 | 1.078-1.273 |
| chrome-dll-120 | diff_hdiffz-max_t20 | 1 | 3 | 0.184 | 0.000 | 0.165-0.184 |
| chrome-dll-120 | diff_bidiff_t20 | 1 | 3 | 5.028 | 0.036 | 4.946-5.064 |
| chrome-dll-120 | diff_bidiff-max_t20 | 1 | 3 | 0.064 | 0.000 | 0.059-0.065 |
| chrome-dll-120 | apply | 1 | 3 | 0.395 | 0.000 | 0.376-0.395 |
| chrome-dll-120 | apply_hpatch_t2 | 1 | 3 | 0.391 | 0.002 | 0.384-0.393 |
| chrome-dll-120 | apply_hpatch_t3 | 1 | 3 | 0.393 | 0.001 | 0.382-0.394 |
| chrome-dll-120 | apply_hpatch_t4 | 1 | 3 | 0.387 | 0.002 | 0.379-0.389 |
| chrome-dll-120 | apply_hpatch_t5 | 1 | 3 | 0.389 | 0.001 | 0.381-0.390 |
| chrome-dll-120 | apply_weld-fast | 1 | 3 | 3.175 | 0.038 | 3.101-3.213 |
| chrome-dll-120 | apply_weld-max | 1 | 3 | 0.913 | 0.018 | 0.896-0.949 |
| chrome-dll-120 | apply_weld-mem | 1 | 3 | 0.572 | 0.007 | 0.556-0.579 |
| chrome-dll-120 | apply_hdiffz-fast | 1 | 3 | 0.459 | 0.005 | 0.442-0.465 |
| chrome-dll-120 | apply_hdiffz-max | 1 | 3 | 0.170 | 0.002 | 0.167-0.172 |
| chrome-dll-120 | apply_bidiff_t1 | 1 | 3 | 0.548 | 0.003 | 0.523-0.551 |
| chrome-dll-120 | apply_bidiff-max_t1 | 1 | 3 | 0.597 | 0.001 | 0.579-0.598 |
| chrome-dll-120 | apply_bidiff_t20 | 1 | 3 | 2.308 | 0.024 | 2.246-2.332 |
| chrome-dll-120 | apply_bidiff-max_t20 | 1 | 3 | 2.311 | 0.023 | 2.288-2.400 |
| courgette-setup | diff_t20 | 1 | 3 | 0.855 | 0.005 | 0.849-0.914 |
| courgette-setup | diff_weld-fast_t20 | 1 | 3 | 2.755 | 0.028 | 2.727-3.169 |
| courgette-setup | diff_weld-max_t20 | 1 | 3 | 0.478 | 0.006 | 0.472-0.490 |
| courgette-setup | diff_hdiffz-fast_t20 | 1 | 3 | 1.923 | 0.032 | 1.891-2.098 |
| courgette-setup | diff_hdiffz-max_t20 | 1 | 3 | 0.847 | 0.043 | 0.802-0.890 |
| courgette-setup | diff_bidiff_t20 | 1 | 3 | 2.038 | 0.031 | 2.007-2.072 |
| courgette-setup | diff_bidiff-max_t20 | 1 | 3 | 0.220 | 0.006 | 0.206-0.225 |
| courgette-setup | apply | 1 | 3 | 1.391 | 0.018 | 1.258-1.410 |
| courgette-setup | apply_hpatch_t2 | 1 | 3 | 1.329 | 0.006 | 1.304-1.335 |
| courgette-setup | apply_hpatch_t3 | 1 | 3 | 1.174 | 0.133 | 1.040-1.440 |
| courgette-setup | apply_hpatch_t4 | 1 | 3 | 1.124 | 0.054 | 1.070-1.408 |
| courgette-setup | apply_hpatch_t5 | 1 | 3 | 1.232 | 0.039 | 1.083-1.271 |
| courgette-setup | apply_weld-fast | 1 | 3 | 1.265 | 0.018 | 1.247-1.482 |
| courgette-setup | apply_weld-max | 1 | 3 | 1.064 | 0.005 | 0.928-1.069 |
| courgette-setup | apply_weld-mem | 1 | 3 | 0.948 | 0.032 | 0.916-1.051 |
| courgette-setup | apply_hdiffz-fast | 1 | 3 | 1.304 | 0.096 | 1.208-1.435 |
| courgette-setup | apply_hdiffz-max | 1 | 3 | 1.122 | 0.029 | 1.093-1.181 |
| courgette-setup | apply_bidiff_t1 | 1 | 3 | 0.942 | 0.076 | 0.866-1.022 |
| courgette-setup | apply_bidiff-max_t1 | 1 | 3 | 1.019 | 0.034 | 0.926-1.053 |
| courgette-setup | apply_bidiff_t20 | 1 | 3 | 0.845 | 0.015 | 0.830-0.974 |
| courgette-setup | apply_bidiff-max_t20 | 1 | 3 | 0.920 | 0.012 | 0.908-1.007 |
| courgette-chrome64 | diff_t20 | 1 | 3 | 0.998 | 0.001 | 0.997-1.017 |
| courgette-chrome64 | diff_weld-fast_t20 | 1 | 3 | 5.113 | 0.137 | 4.474-5.251 |
| courgette-chrome64 | diff_weld-max_t20 | 1 | 3 | 0.409 | 0.003 | 0.406-0.412 |
| courgette-chrome64 | diff_hdiffz-fast_t20 | 1 | 3 | 3.473 | 0.077 | 3.087-3.550 |
| courgette-chrome64 | diff_hdiffz-max_t20 | 1 | 3 | 1.035 | 0.021 | 0.986-1.056 |
| courgette-chrome64 | diff_bidiff_t20 | 1 | 3 | 3.211 | 0.034 | 3.176-3.285 |
| courgette-chrome64 | diff_bidiff-max_t20 | 1 | 3 | 0.446 | 0.001 | 0.446-0.452 |
| courgette-chrome64 | apply | 1 | 3 | 1.164 | 0.026 | 1.071-1.190 |
| courgette-chrome64 | apply_hpatch_t2 | 1 | 3 | 1.193 | 0.036 | 1.156-1.327 |
| courgette-chrome64 | apply_hpatch_t3 | 1 | 3 | 1.153 | 0.116 | 1.029-1.269 |
| courgette-chrome64 | apply_hpatch_t4 | 1 | 3 | 1.129 | 0.166 | 0.963-1.313 |
| courgette-chrome64 | apply_hpatch_t5 | 1 | 3 | 1.216 | 0.057 | 1.080-1.273 |
| courgette-chrome64 | apply_weld-fast | 1 | 3 | 1.218 | 0.013 | 1.205-1.271 |
| courgette-chrome64 | apply_weld-max | 1 | 3 | 0.877 | 0.022 | 0.837-0.898 |
| courgette-chrome64 | apply_weld-mem | 1 | 3 | 0.961 | 0.062 | 0.899-1.038 |
| courgette-chrome64 | apply_hdiffz-fast | 1 | 3 | 1.125 | 0.023 | 1.102-1.166 |
| courgette-chrome64 | apply_hdiffz-max | 1 | 3 | 0.854 | 0.006 | 0.848-0.861 |
| courgette-chrome64 | apply_bidiff_t1 | 1 | 3 | 0.916 | 0.004 | 0.912-1.009 |
| courgette-chrome64 | apply_bidiff-max_t1 | 1 | 3 | 1.019 | 0.022 | 0.950-1.041 |
| courgette-chrome64 | apply_bidiff_t20 | 1 | 3 | 0.917 | 0.007 | 0.910-1.037 |
| courgette-chrome64 | apply_bidiff-max_t20 | 1 | 3 | 0.953 | 0.012 | 0.926-0.966 |
| libxul-69.0-69.0.1 | diff_t20 | 1 | 3 | 0.239 | 0.001 | 0.238-0.242 |
| libxul-69.0-69.0.1 | diff_weld-fast_t20 | 1 | 3 | 8.957 | 0.114 | 8.843-9.073 |
| libxul-69.0-69.0.1 | diff_weld-max_t20 | 1 | 3 | 0.333 | 0.004 | 0.322-0.337 |
| libxul-69.0-69.0.1 | diff_hdiffz-fast_t20 | 1 | 3 | 1.379 | 0.001 | 1.375-1.380 |
| libxul-69.0-69.0.1 | diff_hdiffz-max_t20 | 1 | 3 | 0.270 | 0.003 | 0.266-0.273 |
| libxul-69.0-69.0.1 | diff_bidiff_t20 | 1 | 3 | 5.866 | 0.111 | 5.482-5.977 |
| libxul-69.0-69.0.1 | diff_bidiff-max_t20 | 1 | 3 | 0.063 | 0.000 | 0.063-0.064 |
| libxul-69.0-69.0.1 | apply | 1 | 3 | 0.415 | 0.002 | 0.413-0.421 |
| libxul-69.0-69.0.1 | apply_hpatch_t2 | 1 | 3 | 0.416 | 0.010 | 0.406-0.431 |
| libxul-69.0-69.0.1 | apply_hpatch_t3 | 1 | 3 | 0.415 | 0.004 | 0.399-0.419 |
| libxul-69.0-69.0.1 | apply_hpatch_t4 | 1 | 3 | 0.412 | 0.007 | 0.395-0.419 |
| libxul-69.0-69.0.1 | apply_hpatch_t5 | 1 | 3 | 0.403 | 0.006 | 0.397-0.410 |
| libxul-69.0-69.0.1 | apply_weld-fast | 1 | 3 | 2.375 | 0.027 | 2.345-2.402 |
| libxul-69.0-69.0.1 | apply_weld-max | 1 | 3 | 0.941 | 0.001 | 0.920-0.942 |
| libxul-69.0-69.0.1 | apply_weld-mem | 1 | 3 | 0.510 | 0.006 | 0.502-0.516 |
| libxul-69.0-69.0.1 | apply_hdiffz-fast | 1 | 3 | 0.410 | 0.004 | 0.391-0.414 |
| libxul-69.0-69.0.1 | apply_hdiffz-max | 1 | 3 | 0.200 | 0.001 | 0.196-0.200 |
| libxul-69.0-69.0.1 | apply_bidiff_t1 | 1 | 3 | 0.447 | 0.009 | 0.437-0.463 |
| libxul-69.0-69.0.1 | apply_bidiff-max_t1 | 1 | 3 | 0.500 | 0.007 | 0.487-0.507 |
| libxul-69.0-69.0.1 | apply_bidiff_t20 | 1 | 3 | 1.604 | 0.025 | 1.547-1.629 |
| libxul-69.0-69.0.1 | apply_bidiff-max_t20 | 1 | 3 | 1.572 | 0.014 | 1.556-1.587 |
| curl-7.85.0-7.86.0 | diff_t20 | 1 | 3 | 0.518 | 0.008 | 0.507-0.526 |
| curl-7.85.0-7.86.0 | diff_weld-fast_t20 | 1 | 3 | 5.545 | 0.083 | 5.461-5.769 |
| curl-7.85.0-7.86.0 | diff_weld-max_t20 | 1 | 3 | 0.455 | 0.002 | 0.449-0.456 |
| curl-7.85.0-7.86.0 | diff_hdiffz-fast_t20 | 1 | 3 | 1.916 | 0.018 | 1.898-1.943 |
| curl-7.85.0-7.86.0 | diff_hdiffz-max_t20 | 1 | 3 | 0.571 | 0.004 | 0.562-0.575 |
| curl-7.85.0-7.86.0 | diff_bidiff_t20 | 1 | 3 | 4.903 | 0.037 | 4.733-4.940 |
| curl-7.85.0-7.86.0 | diff_bidiff-max_t20 | 1 | 3 | 0.153 | 0.000 | 0.152-0.154 |
| curl-7.85.0-7.86.0 | apply | 1 | 3 | 0.503 | 0.002 | 0.500-0.520 |
| curl-7.85.0-7.86.0 | apply_hpatch_t2 | 1 | 3 | 0.516 | 0.000 | 0.453-0.516 |
| curl-7.85.0-7.86.0 | apply_hpatch_t3 | 1 | 3 | 0.502 | 0.017 | 0.480-0.519 |
| curl-7.85.0-7.86.0 | apply_hpatch_t4 | 1 | 3 | 0.514 | 0.003 | 0.460-0.517 |
| curl-7.85.0-7.86.0 | apply_hpatch_t5 | 1 | 3 | 0.512 | 0.009 | 0.483-0.520 |
| curl-7.85.0-7.86.0 | apply_weld-fast | 1 | 3 | 0.984 | 0.025 | 0.960-1.046 |
| curl-7.85.0-7.86.0 | apply_weld-max | 1 | 3 | 0.687 | 0.003 | 0.684-0.701 |
| curl-7.85.0-7.86.0 | apply_weld-mem | 1 | 3 | 0.406 | 0.001 | 0.397-0.407 |
| curl-7.85.0-7.86.0 | apply_hdiffz-fast | 1 | 3 | 0.549 | 0.007 | 0.515-0.556 |
| curl-7.85.0-7.86.0 | apply_hdiffz-max | 1 | 3 | 0.380 | 0.002 | 0.378-0.390 |
| curl-7.85.0-7.86.0 | apply_bidiff_t1 | 1 | 3 | 0.386 | 0.003 | 0.375-0.389 |
| curl-7.85.0-7.86.0 | apply_bidiff-max_t1 | 1 | 3 | 0.395 | 0.004 | 0.390-0.401 |
| curl-7.85.0-7.86.0 | apply_bidiff_t20 | 1 | 3 | 0.682 | 0.004 | 0.639-0.686 |
| curl-7.85.0-7.86.0 | apply_bidiff-max_t20 | 1 | 3 | 0.651 | 0.018 | 0.602-0.669 |
| postgresql-14.6-15.1 | diff_t20 | 1 | 3 | 0.401 | 0.005 | 0.390-0.406 |
| postgresql-14.6-15.1 | diff_weld-fast_t20 | 1 | 3 | 10.115 | 0.122 | 9.548-10.237 |
| postgresql-14.6-15.1 | diff_weld-max_t20 | 1 | 3 | 0.522 | 0.004 | 0.519-0.532 |
| postgresql-14.6-15.1 | diff_hdiffz-fast_t20 | 1 | 3 | 0.868 | 0.000 | 0.843-0.868 |
| postgresql-14.6-15.1 | diff_hdiffz-max_t20 | 1 | 3 | 0.479 | 0.005 | 0.474-0.487 |
| postgresql-14.6-15.1 | diff_bidiff_t20 | 1 | 3 | 6.520 | 0.034 | 6.486-6.763 |
| postgresql-14.6-15.1 | diff_bidiff-max_t20 | 1 | 3 | 0.104 | 0.000 | 0.102-0.105 |
| postgresql-14.6-15.1 | apply | 1 | 3 | 0.215 | 0.000 | 0.214-0.218 |
| postgresql-14.6-15.1 | apply_hpatch_t2 | 1 | 3 | 0.209 | 0.008 | 0.200-0.220 |
| postgresql-14.6-15.1 | apply_hpatch_t3 | 1 | 3 | 0.202 | 0.001 | 0.200-0.208 |
| postgresql-14.6-15.1 | apply_hpatch_t4 | 1 | 3 | 0.201 | 0.002 | 0.199-0.210 |
| postgresql-14.6-15.1 | apply_hpatch_t5 | 1 | 3 | 0.200 | 0.003 | 0.197-0.210 |
| postgresql-14.6-15.1 | apply_weld-fast | 1 | 3 | 0.936 | 0.004 | 0.933-0.997 |
| postgresql-14.6-15.1 | apply_weld-max | 1 | 3 | 0.574 | 0.027 | 0.547-0.606 |
| postgresql-14.6-15.1 | apply_weld-mem | 1 | 3 | 0.207 | 0.004 | 0.202-0.213 |
| postgresql-14.6-15.1 | apply_hdiffz-fast | 1 | 3 | 0.228 | 0.001 | 0.228-0.243 |
| postgresql-14.6-15.1 | apply_hdiffz-max | 1 | 3 | 0.150 | 0.002 | 0.148-0.158 |
| postgresql-14.6-15.1 | apply_bidiff_t1 | 1 | 3 | 0.222 | 0.002 | 0.220-0.225 |
| postgresql-14.6-15.1 | apply_bidiff-max_t1 | 1 | 3 | 0.228 | 0.002 | 0.226-0.242 |
| postgresql-14.6-15.1 | apply_bidiff_t20 | 1 | 3 | 0.711 | 0.027 | 0.684-0.754 |
| postgresql-14.6-15.1 | apply_bidiff-max_t20 | 1 | 3 | 0.725 | 0.014 | 0.599-0.739 |
| ffmpeg-4.4.3-5.1.2 | diff_t20 | 1 | 3 | 0.493 | 0.006 | 0.420-0.500 |
| ffmpeg-4.4.3-5.1.2 | diff_weld-fast_t20 | 1 | 3 | 11.503 | 0.187 | 10.330-11.690 |
| ffmpeg-4.4.3-5.1.2 | diff_weld-max_t20 | 1 | 3 | 0.620 | 0.012 | 0.537-0.632 |
| ffmpeg-4.4.3-5.1.2 | diff_hdiffz-fast_t20 | 1 | 3 | 2.030 | 0.011 | 1.734-2.041 |
| ffmpeg-4.4.3-5.1.2 | diff_hdiffz-max_t20 | 1 | 3 | 0.602 | 0.002 | 0.511-0.604 |
| ffmpeg-4.4.3-5.1.2 | diff_bidiff_t20 | 1 | 3 | 8.394 | 0.007 | 7.190-8.401 |
| ffmpeg-4.4.3-5.1.2 | diff_bidiff-max_t20 | 1 | 3 | 0.244 | 0.010 | 0.218-0.254 |
| ffmpeg-4.4.3-5.1.2 | apply | 1 | 3 | 0.226 | 0.000 | 0.214-0.226 |
| ffmpeg-4.4.3-5.1.2 | apply_hpatch_t2 | 1 | 3 | 0.214 | 0.001 | 0.214-0.220 |
| ffmpeg-4.4.3-5.1.2 | apply_hpatch_t3 | 1 | 3 | 0.211 | 0.001 | 0.207-0.211 |
| ffmpeg-4.4.3-5.1.2 | apply_hpatch_t4 | 1 | 3 | 0.208 | 0.001 | 0.207-0.214 |
| ffmpeg-4.4.3-5.1.2 | apply_hpatch_t5 | 1 | 3 | 0.211 | 0.002 | 0.207-0.213 |
| ffmpeg-4.4.3-5.1.2 | apply_weld-fast | 1 | 3 | 1.033 | 0.035 | 0.999-1.073 |
| ffmpeg-4.4.3-5.1.2 | apply_weld-max | 1 | 3 | 0.566 | 0.006 | 0.556-0.573 |
| ffmpeg-4.4.3-5.1.2 | apply_weld-mem | 1 | 3 | 0.200 | 0.002 | 0.195-0.202 |
| ffmpeg-4.4.3-5.1.2 | apply_hdiffz-fast | 1 | 3 | 0.277 | 0.001 | 0.275-0.291 |
| ffmpeg-4.4.3-5.1.2 | apply_hdiffz-max | 1 | 3 | 0.160 | 0.001 | 0.159-0.161 |
| ffmpeg-4.4.3-5.1.2 | apply_bidiff_t1 | 1 | 3 | 0.271 | 0.004 | 0.263-0.275 |
| ffmpeg-4.4.3-5.1.2 | apply_bidiff-max_t1 | 1 | 3 | 0.277 | 0.002 | 0.271-0.280 |
| ffmpeg-4.4.3-5.1.2 | apply_bidiff_t20 | 1 | 3 | 0.688 | 0.012 | 0.676-0.735 |
| ffmpeg-4.4.3-5.1.2 | apply_bidiff-max_t20 | 1 | 3 | 0.727 | 0.001 | 0.709-0.729 |
| go-1.19.2-1.19.3 | diff_t20 | 1 | 3 | 0.346 | 0.005 | 0.331-0.350 |
| go-1.19.2-1.19.3 | diff_weld-fast_t20 | 1 | 3 | 13.182 | 0.009 | 12.644-13.191 |
| go-1.19.2-1.19.3 | diff_weld-max_t20 | 1 | 3 | 0.396 | 0.003 | 0.379-0.399 |
| go-1.19.2-1.19.3 | diff_hdiffz-fast_t20 | 1 | 3 | 2.626 | 0.016 | 2.492-2.642 |
| go-1.19.2-1.19.3 | diff_hdiffz-max_t20 | 1 | 3 | 0.431 | 0.001 | 0.412-0.431 |
| go-1.19.2-1.19.3 | diff_bidiff_t20 | 1 | 3 | 6.242 | 0.119 | 6.023-6.360 |
| go-1.19.2-1.19.3 | diff_bidiff-max_t20 | 1 | 3 | 0.148 | 0.003 | 0.144-0.152 |
| go-1.19.2-1.19.3 | apply | 1 | 3 | 0.509 | 0.016 | 0.493-0.529 |
| go-1.19.2-1.19.3 | apply_hpatch_t2 | 1 | 3 | 0.473 | 0.003 | 0.470-0.508 |
| go-1.19.2-1.19.3 | apply_hpatch_t3 | 1 | 3 | 0.472 | 0.015 | 0.456-0.488 |
| go-1.19.2-1.19.3 | apply_hpatch_t4 | 1 | 3 | 0.450 | 0.014 | 0.436-0.466 |
| go-1.19.2-1.19.3 | apply_hpatch_t5 | 1 | 3 | 0.447 | 0.009 | 0.438-0.476 |
| go-1.19.2-1.19.3 | apply_weld-fast | 1 | 3 | 1.396 | 0.051 | 1.336-1.447 |
| go-1.19.2-1.19.3 | apply_weld-max | 1 | 3 | 0.299 | 0.006 | 0.290-0.305 |
| go-1.19.2-1.19.3 | apply_weld-mem | 1 | 3 | 0.332 | 0.009 | 0.324-0.346 |
| go-1.19.2-1.19.3 | apply_hdiffz-fast | 1 | 3 | 0.476 | 0.005 | 0.471-0.504 |
| go-1.19.2-1.19.3 | apply_hdiffz-max | 1 | 3 | 0.174 | 0.005 | 0.169-0.179 |
| go-1.19.2-1.19.3 | apply_bidiff_t1 | 1 | 3 | 0.283 | 0.006 | 0.272-0.289 |
| go-1.19.2-1.19.3 | apply_bidiff-max_t1 | 1 | 3 | 0.290 | 0.005 | 0.285-0.301 |
| go-1.19.2-1.19.3 | apply_bidiff_t20 | 1 | 3 | 0.918 | 0.007 | 0.898-0.925 |
| go-1.19.2-1.19.3 | apply_bidiff-max_t20 | 1 | 3 | 0.911 | 0.015 | 0.897-0.958 |
| vscode-1.69.2-1.73.1 | diff_t20 | 1 | 3 | 0.422 | 0.002 | 0.417-0.424 |
| vscode-1.69.2-1.73.1 | diff_weld-fast_t20 | 1 | 3 | 20.562 | 0.008 | 20.554-20.651 |
| vscode-1.69.2-1.73.1 | diff_weld-max_t20 | 1 | 3 | 0.315 | 0.001 | 0.314-0.316 |
| vscode-1.69.2-1.73.1 | diff_hdiffz-fast_t20 | 1 | 3 | 3.992 | 0.019 | 3.973-4.011 |
| vscode-1.69.2-1.73.1 | diff_hdiffz-max_t20 | 1 | 3 | 0.389 | 0.001 | 0.388-0.392 |
| vscode-1.69.2-1.73.1 | diff_bidiff_t20 | 1 | 3 | 9.735 | 0.063 | 9.624-9.799 |
| vscode-1.69.2-1.73.1 | diff_bidiff-max_t20 | 1 | 3 | 0.244 | 0.000 | 0.242-0.245 |
| vscode-1.69.2-1.73.1 | apply | 1 | 3 | 0.813 | 0.004 | 0.803-0.817 |
| vscode-1.69.2-1.73.1 | apply_hpatch_t2 | 1 | 3 | 0.810 | 0.001 | 0.809-0.812 |
| vscode-1.69.2-1.73.1 | apply_hpatch_t3 | 1 | 3 | 0.811 | 0.005 | 0.806-0.817 |
| vscode-1.69.2-1.73.1 | apply_hpatch_t4 | 1 | 3 | 0.793 | 0.003 | 0.790-0.797 |
| vscode-1.69.2-1.73.1 | apply_hpatch_t5 | 1 | 3 | 0.798 | 0.001 | 0.789-0.799 |
| vscode-1.69.2-1.73.1 | apply_weld-fast | 1 | 3 | 8.138 | 0.002 | 8.136-8.413 |
| vscode-1.69.2-1.73.1 | apply_weld-max | 1 | 3 | 0.469 | 0.003 | 0.464-0.472 |
| vscode-1.69.2-1.73.1 | apply_weld-mem | 1 | 3 | 0.997 | 0.015 | 0.982-1.013 |
| vscode-1.69.2-1.73.1 | apply_hdiffz-fast | 1 | 3 | 1.689 | 0.013 | 1.676-1.712 |
| vscode-1.69.2-1.73.1 | apply_hdiffz-max | 1 | 3 | 0.340 | 0.002 | 0.338-0.343 |
| vscode-1.69.2-1.73.1 | apply_bidiff_t1 | 1 | 3 | 1.490 | 0.003 | 1.487-1.497 |
| vscode-1.69.2-1.73.1 | apply_bidiff-max_t1 | 1 | 3 | 1.502 | 0.006 | 1.488-1.508 |
| vscode-1.69.2-1.73.1 | apply_bidiff_t20 | 1 | 3 | 6.205 | 0.015 | 6.175-6.219 |
| vscode-1.69.2-1.73.1 | apply_bidiff-max_t20 | 1 | 3 | 6.148 | 0.016 | 6.132-6.269 |
| python-3.7.3-3.8.1 | diff_t20 | 1 | 3 | 0.524 | 0.004 | 0.521-0.537 |
| python-3.7.3-3.8.1 | diff_weld-fast_t20 | 1 | 3 | 12.286 | 0.149 | 12.137-13.088 |
| python-3.7.3-3.8.1 | diff_weld-max_t20 | 1 | 3 | 0.486 | 0.010 | 0.465-0.496 |
| python-3.7.3-3.8.1 | diff_hdiffz-fast_t20 | 1 | 3 | 2.613 | 0.000 | 2.612-2.754 |
| python-3.7.3-3.8.1 | diff_hdiffz-max_t20 | 1 | 3 | 0.637 | 0.001 | 0.636-0.663 |
| python-3.7.3-3.8.1 | diff_bidiff_t20 | 1 | 3 | 7.292 | 0.014 | 7.277-7.448 |
| python-3.7.3-3.8.1 | diff_bidiff-max_t20 | 1 | 3 | 0.271 | 0.005 | 0.267-0.285 |
| python-3.7.3-3.8.1 | apply | 1 | 3 | 1.397 | 0.042 | 1.334-1.440 |
| python-3.7.3-3.8.1 | apply_hpatch_t2 | 1 | 3 | 1.314 | 0.044 | 1.270-1.379 |
| python-3.7.3-3.8.1 | apply_hpatch_t3 | 1 | 3 | 1.253 | 0.021 | 1.109-1.274 |
| python-3.7.3-3.8.1 | apply_hpatch_t4 | 1 | 3 | 1.250 | 0.031 | 1.219-1.304 |
| python-3.7.3-3.8.1 | apply_hpatch_t5 | 1 | 3 | 1.242 | 0.041 | 1.201-1.283 |
| python-3.7.3-3.8.1 | apply_weld-fast | 1 | 3 | 4.942 | 0.259 | 4.651-5.201 |
| python-3.7.3-3.8.1 | apply_weld-max | 1 | 3 | 0.686 | 0.006 | 0.680-0.730 |
| python-3.7.3-3.8.1 | apply_weld-mem | 1 | 3 | 1.011 | 0.006 | 0.975-1.018 |
| python-3.7.3-3.8.1 | apply_hdiffz-fast | 1 | 3 | 1.643 | 0.019 | 1.624-1.734 |
| python-3.7.3-3.8.1 | apply_hdiffz-max | 1 | 3 | 0.817 | 0.008 | 0.809-0.838 |
| python-3.7.3-3.8.1 | apply_bidiff_t1 | 1 | 3 | 1.377 | 0.010 | 1.367-1.400 |
| python-3.7.3-3.8.1 | apply_bidiff-max_t1 | 1 | 3 | 1.366 | 0.015 | 1.351-1.474 |
| python-3.7.3-3.8.1 | apply_bidiff_t20 | 1 | 3 | 3.667 | 0.066 | 3.601-3.800 |
| python-3.7.3-3.8.1 | apply_bidiff-max_t20 | 1 | 3 | 3.624 | 0.108 | 3.516-3.907 |
| micropython-esp8266 | diff_t20 | 1 | 3 | 0.635 | 0.031 | 0.604-0.699 |
| micropython-esp8266 | diff_weld-fast_t20 | 1 | 3 | 2.815 | 0.018 | 2.798-2.932 |
| micropython-esp8266 | diff_weld-max_t20 | 1 | 3 | 0.639 | 0.020 | 0.619-0.661 |
| micropython-esp8266 | diff_hdiffz-fast_t20 | 1 | 3 | 1.846 | 0.089 | 1.756-1.936 |
| micropython-esp8266 | diff_hdiffz-max_t20 | 1 | 3 | 0.706 | 0.014 | 0.647-0.720 |
| micropython-esp8266 | diff_bidiff_t20 | 1 | 3 | 1.869 | 0.088 | 1.781-2.153 |
| micropython-esp8266 | diff_bidiff-max_t20 | 1 | 3 | 0.197 | 0.002 | 0.180-0.200 |
| micropython-esp8266 | apply | 1 | 3 | 0.855 | 0.023 | 0.832-1.035 |
| micropython-esp8266 | apply_hpatch_t2 | 1 | 3 | 1.011 | 0.019 | 0.880-1.030 |
| micropython-esp8266 | apply_hpatch_t3 | 1 | 3 | 0.911 | 0.053 | 0.858-0.983 |
| micropython-esp8266 | apply_hpatch_t4 | 1 | 3 | 0.922 | 0.080 | 0.842-1.059 |
| micropython-esp8266 | apply_hpatch_t5 | 1 | 3 | 0.910 | 0.079 | 0.761-0.989 |
| micropython-esp8266 | apply_weld-fast | 1 | 3 | 1.056 | 0.032 | 0.888-1.089 |
| micropython-esp8266 | apply_weld-max | 1 | 3 | 0.769 | 0.032 | 0.737-0.801 |
| micropython-esp8266 | apply_weld-mem | 1 | 3 | 0.928 | 0.060 | 0.833-0.989 |
| micropython-esp8266 | apply_hdiffz-fast | 1 | 3 | 0.967 | 0.006 | 0.951-0.972 |
| micropython-esp8266 | apply_hdiffz-max | 1 | 3 | 0.798 | 0.080 | 0.717-0.891 |
| micropython-esp8266 | apply_bidiff_t1 | 1 | 3 | 0.801 | 0.002 | 0.799-0.857 |
| micropython-esp8266 | apply_bidiff-max_t1 | 1 | 3 | 0.750 | 0.038 | 0.713-0.864 |
| micropython-esp8266 | apply_bidiff_t20 | 1 | 3 | 0.713 | 0.025 | 0.636-0.739 |
| micropython-esp8266 | apply_bidiff-max_t20 | 1 | 3 | 0.719 | 0.024 | 0.695-0.847 |
| fenix-132-133 | diff_t20 | 1 | 3 | 0.750 | 0.003 | 0.747-0.781 |
| fenix-132-133 | diff_weld-fast_t20 | 1 | 3 | 37.572 | 1.059 | 31.714-38.631 |
| fenix-132-133 | diff_weld-max_t20 | 1 | 3 | 0.339 | 0.000 | 0.337-0.339 |
| fenix-132-133 | diff_hdiffz-fast_t20 | 1 | 3 | 22.564 | 0.165 | 21.858-22.729 |
| fenix-132-133 | diff_hdiffz-max_t20 | 1 | 3 | 1.006 | 0.001 | 0.999-1.007 |
| fenix-132-133 | diff_bidiff_t20 | 1 | 3 | 21.972 | 0.059 | 21.629-22.032 |
| fenix-132-133 | diff_bidiff-max_t20 | 1 | 3 | 0.966 | 0.005 | 0.961-0.975 |
| fenix-132-133 | apply | 1 | 3 | 9.438 | 0.097 | 9.341-9.861 |
| fenix-132-133 | apply_hpatch_t2 | 1 | 3 | 9.382 | 0.027 | 8.773-9.409 |
| fenix-132-133 | apply_hpatch_t3 | 1 | 3 | 9.436 | 0.019 | 9.416-9.654 |
| fenix-132-133 | apply_hpatch_t4 | 1 | 3 | 8.732 | 0.057 | 8.675-9.071 |
| fenix-132-133 | apply_hpatch_t5 | 1 | 3 | 8.761 | 0.043 | 8.718-8.948 |
| fenix-132-133 | apply_weld-fast | 1 | 3 | 15.760 | 0.114 | 15.647-15.934 |
| fenix-132-133 | apply_weld-max | 1 | 3 | 0.780 | 0.005 | 0.774-0.789 |
| fenix-132-133 | apply_weld-mem | 1 | 3 | 0.993 | 0.004 | 0.986-0.997 |
| fenix-132-133 | apply_hdiffz-fast | 1 | 3 | 11.981 | 0.188 | 11.793-12.175 |
| fenix-132-133 | apply_hdiffz-max | 1 | 3 | 1.105 | 0.001 | 1.105-1.129 |
| fenix-132-133 | apply_bidiff_t1 | 1 | 3 | 5.602 | 0.040 | 5.266-5.642 |
| fenix-132-133 | apply_bidiff-max_t1 | 1 | 3 | 5.378 | 0.058 | 5.259-5.436 |
| fenix-132-133 | apply_bidiff_t20 | 1 | 3 | 14.752 | 0.008 | 14.744-14.867 |
| fenix-132-133 | apply_bidiff-max_t20 | 1 | 3 | 14.991 | 0.014 | 14.921-15.005 |
| debian-netinst-12.7-12.8 | diff_t20 | 1 | 3 | 0.483 | 0.001 | 0.463-0.484 |
| debian-netinst-12.7-12.8 | diff_weld-fast_t20 | 1 | 3 | 13.681 | 0.145 | 6.426-13.826 |
| debian-netinst-12.7-12.8 | diff_weld-max_t20 | 1 | 3 | 0.661 | 0.016 | 0.629-0.677 |
| debian-netinst-12.7-12.8 | diff_hdiffz-fast_t20 | 1 | 3 | 5.233 | 0.074 | 5.159-5.413 |
| debian-netinst-12.7-12.8 | diff_hdiffz-max_t20 | 1 | 3 | 0.527 | 0.001 | 0.517-0.528 |
| debian-netinst-12.7-12.8 | diff_bidiff_t20 | 1 | 3 | 5.760 | 0.050 | 5.711-5.861 |
| debian-netinst-12.7-12.8 | diff_bidiff-max_t20 | 1 | 3 | 0.407 | 0.006 | 0.401-0.414 |
| debian-netinst-12.7-12.8 | apply | 1 | 3 | 5.030 | 0.249 | 4.782-5.285 |
| debian-netinst-12.7-12.8 | apply_hpatch_t2 | 1 | 3 | 5.153 | 0.022 | 5.132-5.175 |
| debian-netinst-12.7-12.8 | apply_hpatch_t3 | 1 | 3 | 4.935 | 0.034 | 4.588-4.969 |
| debian-netinst-12.7-12.8 | apply_hpatch_t4 | 1 | 3 | 4.299 | 0.046 | 4.227-4.345 |
| debian-netinst-12.7-12.8 | apply_hpatch_t5 | 1 | 3 | 4.563 | 0.053 | 4.430-4.616 |
| debian-netinst-12.7-12.8 | apply_weld-fast | 1 | 3 | 8.948 | 0.061 | 8.847-9.009 |
| debian-netinst-12.7-12.8 | apply_weld-max | 1 | 3 | 0.981 | 0.007 | 0.956-0.988 |
| debian-netinst-12.7-12.8 | apply_weld-mem | 1 | 3 | 1.037 | 0.012 | 1.015-1.049 |
| debian-netinst-12.7-12.8 | apply_hdiffz-fast | 1 | 3 | 5.882 | 0.049 | 5.769-5.931 |
| debian-netinst-12.7-12.8 | apply_hdiffz-max | 1 | 3 | 0.672 | 0.004 | 0.654-0.675 |
| debian-netinst-12.7-12.8 | apply_bidiff_t1 | 1 | 3 | 2.393 | 0.020 | 2.373-2.474 |
| debian-netinst-12.7-12.8 | apply_bidiff-max_t1 | 1 | 3 | 2.412 | 0.030 | 2.347-2.443 |
| debian-netinst-12.7-12.8 | apply_bidiff_t20 | 1 | 3 | 7.451 | 0.145 | 7.306-7.750 |
| debian-netinst-12.7-12.8 | apply_bidiff-max_t20 | 1 | 3 | 7.479 | 0.025 | 7.454-7.705 |
| debian-cloud-qcow2 | diff_t20 | 1 | 3 | 0.278 | 0.009 | 0.253-0.287 |
| debian-cloud-qcow2 | diff_weld-fast_t20 | 1 | 3 | 10.143 | 0.045 | 10.098-10.337 |
| debian-cloud-qcow2 | diff_weld-max_t20 | 1 | 3 | 0.477 | 0.002 | 0.462-0.479 |
| debian-cloud-qcow2 | diff_hdiffz-fast_t20 | 1 | 3 | 4.317 | 0.035 | 4.282-4.378 |
| debian-cloud-qcow2 | diff_hdiffz-max_t20 | 1 | 3 | 0.264 | 0.001 | 0.263-0.273 |
| debian-cloud-qcow2 | diff_bidiff_t20 | 1 | 3 | 4.489 | 0.003 | 4.486-4.543 |
| debian-cloud-qcow2 | diff_bidiff-max_t20 | 1 | 3 | 0.347 | 0.001 | 0.346-0.355 |
| debian-cloud-qcow2 | apply | 1 | 3 | 0.466 | 0.001 | 0.461-0.466 |
| debian-cloud-qcow2 | apply_hpatch_t2 | 1 | 3 | 0.463 | 0.010 | 0.450-0.473 |
| debian-cloud-qcow2 | apply_hpatch_t3 | 1 | 3 | 0.437 | 0.004 | 0.433-0.455 |
| debian-cloud-qcow2 | apply_hpatch_t4 | 1 | 3 | 0.406 | 0.004 | 0.402-0.424 |
| debian-cloud-qcow2 | apply_hpatch_t5 | 1 | 3 | 0.402 | 0.002 | 0.371-0.403 |
| debian-cloud-qcow2 | apply_weld-fast | 1 | 3 | 1.024 | 0.022 | 1.002-1.072 |
| debian-cloud-qcow2 | apply_weld-max | 1 | 3 | 0.104 | 0.001 | 0.102-0.107 |
| debian-cloud-qcow2 | apply_weld-mem | 1 | 3 | 0.293 | 0.002 | 0.270-0.295 |
| debian-cloud-qcow2 | apply_hdiffz-fast | 1 | 3 | 0.619 | 0.003 | 0.616-0.670 |
| debian-cloud-qcow2 | apply_hdiffz-max | 1 | 3 | 0.034 | 0.000 | 0.034-0.036 |
| debian-cloud-qcow2 | apply_bidiff_t1 | 1 | 3 | 0.290 | 0.000 | 0.290-0.295 |
| debian-cloud-qcow2 | apply_bidiff-max_t1 | 1 | 3 | 0.284 | 0.002 | 0.281-0.296 |
| debian-cloud-qcow2 | apply_bidiff_t20 | 1 | 3 | 0.914 | 0.009 | 0.904-0.961 |
| debian-cloud-qcow2 | apply_bidiff-max_t20 | 1 | 3 | 0.924 | 0.016 | 0.909-0.967 |
| obs-pdb-32.0.0-32.0.1 | diff_t20 | 1 | 3 | 0.285 | 0.000 | 0.284-0.286 |
| obs-pdb-32.0.0-32.0.1 | diff_weld-fast_t20 | 1 | 3 | 11.645 | 0.046 | 11.573-11.691 |
| obs-pdb-32.0.0-32.0.1 | diff_weld-max_t20 | 1 | 3 | 0.733 | 0.011 | 0.715-0.744 |
| obs-pdb-32.0.0-32.0.1 | diff_hdiffz-fast_t20 | 1 | 3 | 1.061 | 0.001 | 1.060-1.074 |
| obs-pdb-32.0.0-32.0.1 | diff_hdiffz-max_t20 | 1 | 3 | 0.319 | 0.001 | 0.318-0.320 |
| obs-pdb-32.0.0-32.0.1 | diff_bidiff_t20 | 1 | 3 | 6.744 | 0.046 | 6.698-6.795 |
| obs-pdb-32.0.0-32.0.1 | diff_bidiff-max_t20 | 1 | 3 | 0.088 | 0.000 | 0.088-0.089 |
| obs-pdb-32.0.0-32.0.1 | apply | 1 | 3 | 0.124 | 0.000 | 0.121-0.124 |
| obs-pdb-32.0.0-32.0.1 | apply_hpatch_t2 | 1 | 3 | 0.121 | 0.002 | 0.118-0.123 |
| obs-pdb-32.0.0-32.0.1 | apply_hpatch_t3 | 1 | 3 | 0.120 | 0.001 | 0.120-0.124 |
| obs-pdb-32.0.0-32.0.1 | apply_hpatch_t4 | 1 | 3 | 0.120 | 0.001 | 0.117-0.121 |
| obs-pdb-32.0.0-32.0.1 | apply_hpatch_t5 | 1 | 3 | 0.120 | 0.002 | 0.118-0.122 |
| obs-pdb-32.0.0-32.0.1 | apply_weld-fast | 1 | 3 | 1.013 | 0.029 | 0.978-1.042 |
| obs-pdb-32.0.0-32.0.1 | apply_weld-max | 1 | 3 | 0.298 | 0.009 | 0.288-0.314 |
| obs-pdb-32.0.0-32.0.1 | apply_weld-mem | 1 | 3 | 0.163 | 0.002 | 0.161-0.167 |
| obs-pdb-32.0.0-32.0.1 | apply_hdiffz-fast | 1 | 3 | 0.152 | 0.001 | 0.147-0.153 |
| obs-pdb-32.0.0-32.0.1 | apply_hdiffz-max | 1 | 3 | 0.069 | 0.000 | 0.067-0.069 |
| obs-pdb-32.0.0-32.0.1 | apply_bidiff_t1 | 1 | 3 | 0.186 | 0.003 | 0.184-0.190 |
| obs-pdb-32.0.0-32.0.1 | apply_bidiff-max_t1 | 1 | 3 | 0.196 | 0.001 | 0.193-0.197 |
| obs-pdb-32.0.0-32.0.1 | apply_bidiff_t20 | 1 | 3 | 0.714 | 0.005 | 0.689-0.719 |
| obs-pdb-32.0.0-32.0.1 | apply_bidiff-max_t20 | 1 | 3 | 0.711 | 0.004 | 0.696-0.715 |

Requested thread counts are stored per sample; they are not counts of workers a tool started.

Per-operation command-line measurements (all windows pooled for descriptive medians only; use the separate-window paired comparisons for decisions):

| pair | operation | samples | requested threads | median elapsed s | median CPU s | peak MiB | patch bytes min-max |
|---|---|---:|---|---:|---:|---:|---|
| linux-6.6-6.7 | weld_diff_t20 | 3 | 20 | 3.747366 | 43.140625 | 3687.2 | 3655135-3655135 |
| linux-6.6-6.7 | weld-fast_diff_t20 | 3 | 20 | 0.865332 | 12.687500 | 2875.0 | 4647147-4647147 |
| linux-6.6-6.7 | weld-max_diff_t20 | 3 | 20 | 10.705011 | 103.531250 | 4546.3 | 3312877-3312877 |
| linux-6.6-6.7 | hdiffz_diff_t20 | 3 | 20 | 16.863342 | 38.828125 | 447.4 | 3968467-3968467 |
| linux-6.6-6.7 | hdiffz-fast_diff_t20 | 3 | 20 | 5.753958 | 23.421875 | 349.1 | 5108997-5108997 |
| linux-6.6-6.7 | hdiffz-max_diff_t20 | 3 | 20 | 14.135398 | 38.593750 | 449.8 | 3809786-3809786 |
| linux-6.6-6.7 | bidiff_diff_t20 | 3 | 20 | 1.908482 | 16.578125 | 3778.9 | 7018878-7018878 |
| linux-6.6-6.7 | bidiff-max_diff_t20 | 3 | 20 | 26.444899 | 41.203125 | 3810.9 | 6068539-6068539 |
| linux-6.6-6.7 | zstd_diff_t1 | 1 | 1 | 282.168457 | 281.812500 | 3852.1 | 5192747-5192747 |
| linux-6.6-6.7 | zstd-fast_diff_t1 | 1 | 1 | 4.102498 | 4.515625 | 2875.9 | 8182334-8182334 |
| linux-6.6-6.7 | zstd-max_diff_t1 | 1 | 1 | 685.339776 | 682.781250 | 4414.9 | 4723297-4723297 |
| linux-6.6-6.7 | xdelta3_diff_t1 | 1 | 1 | 63.201918 | 63.000000 | 411.6 | 40027410-40027410 |
| linux-6.6-6.7 | xdelta3-fast_diff_t1 | 1 | 1 | 19.262633 | 19.093750 | 169.9 | 57852734-57852734 |
| linux-6.6-6.7 | xdelta3-max_diff_t1 | 1 | 1 | 30.580303 | 30.500000 | 10328.3 | 5515202-5515202 |
| linux-6.6-6.7 | weld_apply | 3 | auto | 0.387252 | 5.531250 | 2769.3 | 3655135-3655135 |
| linux-6.6-6.7 | weld-fast_apply | 3 | auto | 0.384772 | 5.656250 | 2769.3 | 4647147-4647147 |
| linux-6.6-6.7 | weld-max_apply | 3 | auto | 0.394172 | 5.437500 | 2767.0 | 3312877-3312877 |
| linux-6.6-6.7 | weld-mem_apply | 3 | auto | 1.902464 | 1.890625 | 68.5 | 3655135-3655135 |
| linux-6.6-6.7 | hdiffz_apply | 3 | 1 | 1.513196 | 1.421875 | 21.1 | 3968467-3968467 |
| linux-6.6-6.7 | hdiffz-fast_apply | 3 | 1 | 1.308609 | 1.296875 | 21.1 | 5108997-5108997 |
| linux-6.6-6.7 | hdiffz-max_apply | 3 | 1 | 1.607974 | 1.609375 | 28.9 | 3809786-3809786 |
| linux-6.6-6.7 | bidiff_apply | 3 | 1 | 2.046962 | 2.031250 | 2756.0 | 7018878-7018878 |
| linux-6.6-6.7 | bidiff-max_apply | 3 | 1 | 2.035976 | 2.031250 | 2753.8 | 6068539-6068539 |
| linux-6.6-6.7 | hdiffz_apply_t2 | 3 | 2 | 1.528090 | 1.875000 | 21.5 | 3968467-3968467 |
| linux-6.6-6.7 | hdiffz_apply_t3 | 3 | 3 | 1.497272 | 1.921875 | 21.5 | 3968467-3968467 |
| linux-6.6-6.7 | hdiffz_apply_t4 | 3 | 4 | 1.526003 | 1.968750 | 21.5 | 3968467-3968467 |
| linux-6.6-6.7 | hdiffz_apply_t5 | 3 | 5 | 1.531595 | 1.937500 | 21.5 | 3968467-3968467 |
| linux-6.6-6.7 | hdiffz-fast_apply_t2 | 3 | 2 | 1.419955 | 1.781250 | 21.5 | 5108997-5108997 |
| linux-6.6-6.7 | hdiffz-fast_apply_t3 | 3 | 3 | 1.459449 | 1.765625 | 21.5 | 5108997-5108997 |
| linux-6.6-6.7 | hdiffz-fast_apply_t4 | 3 | 4 | 1.479324 | 1.859375 | 21.5 | 5108997-5108997 |
| linux-6.6-6.7 | hdiffz-fast_apply_t5 | 3 | 5 | 1.412989 | 1.718750 | 21.5 | 5108997-5108997 |
| linux-6.6-6.7 | hdiffz-max_apply_t2 | 3 | 2 | 1.755758 | 2.140625 | 29.2 | 3809786-3809786 |
| linux-6.6-6.7 | hdiffz-max_apply_t3 | 3 | 3 | 1.720554 | 2.031250 | 29.3 | 3809786-3809786 |
| linux-6.6-6.7 | hdiffz-max_apply_t4 | 3 | 4 | 1.771220 | 2.140625 | 29.3 | 3809786-3809786 |
| linux-6.6-6.7 | hdiffz-max_apply_t5 | 3 | 5 | 1.716672 | 2.125000 | 29.3 | 3809786-3809786 |
| linux-6.6-6.7 | bidiff_apply_t20 | 3 | 20 | 0.621252 | 6.000000 | 2771.9 | 7018878-7018878 |
| linux-6.6-6.7 | bidiff-max_apply_t20 | 3 | 20 | 0.603178 | 6.218750 | 2772.3 | 6068539-6068539 |
| linux-6.6-6.7 | zstd_apply | 1 | 1 | 1.738980 | 2.156250 | 2746.8 | 5192747-5192747 |
| linux-6.6-6.7 | zstd-fast_apply | 1 | 1 | 1.579071 | 2.171875 | 2746.8 | 8182334-8182334 |
| linux-6.6-6.7 | zstd-max_apply | 1 | 1 | 1.894335 | 2.312500 | 2746.8 | 4723297-4723297 |
| linux-6.6-6.7 | xdelta3_apply | 1 | 1 | 5.558369 | 5.515625 | 89.8 | 40027410-40027410 |
| linux-6.6-6.7 | xdelta3-fast_apply | 1 | 1 | 6.626081 | 6.625000 | 91.1 | 57852734-57852734 |
| linux-6.6-6.7 | xdelta3-max_apply | 1 | 1 | 3.069242 | 3.046875 | 2067.6 | 5515202-5515202 |
| llvm-9.0.0-9.0.1 | weld_diff_t20 | 3 | 20 | 1.182104 | 9.562500 | 1120.4 | 398461-398461 |
| llvm-9.0.0-9.0.1 | weld-fast_diff_t20 | 3 | 20 | 0.249907 | 3.109375 | 774.4 | 734922-734922 |
| llvm-9.0.0-9.0.1 | weld-max_diff_t20 | 3 | 20 | 3.787232 | 44.765625 | 1757.1 | 379185-379185 |
| llvm-9.0.0-9.0.1 | hdiffz_diff_t20 | 3 | 20 | 4.196604 | 12.921875 | 153.5 | 524498-524498 |
| llvm-9.0.0-9.0.1 | hdiffz-fast_diff_t20 | 3 | 20 | 2.429690 | 7.531250 | 106.0 | 941300-941300 |
| llvm-9.0.0-9.0.1 | hdiffz-max_diff_t20 | 3 | 20 | 3.489369 | 12.500000 | 154.2 | 490392-490392 |
| llvm-9.0.0-9.0.1 | bidiff_diff_t20 | 3 | 20 | 0.479984 | 4.593750 | 1002.8 | 1219642-1219642 |
| llvm-9.0.0-9.0.1 | bidiff-max_diff_t20 | 3 | 20 | 33.215448 | 36.921875 | 1034.6 | 975824-975824 |
| llvm-9.0.0-9.0.1 | zstd_diff_t1 | 1 | 1 | 59.329125 | 59.359375 | 1076.4 | 1064174-1064174 |
| llvm-9.0.0-9.0.1 | zstd-fast_diff_t1 | 1 | 1 | 0.818062 | 0.890625 | 771.8 | 1559251-1559251 |
| llvm-9.0.0-9.0.1 | zstd-max_diff_t1 | 1 | 1 | 185.480177 | 184.968750 | 1637.8 | 795248-795248 |
| llvm-9.0.0-9.0.1 | xdelta3_diff_t1 | 1 | 1 | 60.974921 | 60.906250 | 411.1 | 36317654-36317654 |
| llvm-9.0.0-9.0.1 | xdelta3-fast_diff_t1 | 1 | 1 | 13.526608 | 13.515625 | 169.6 | 53428789-53428789 |
| llvm-9.0.0-9.0.1 | xdelta3-max_diff_t1 | 1 | 1 | 5.181219 | 5.156250 | 2645.7 | 902348-902348 |
| llvm-9.0.0-9.0.1 | bsdiff_diff_t1 | 1 | 1 | 187.223759 | 186.593750 | 6606.4 | 360898-360898 |
| llvm-9.0.0-9.0.1 | weld_apply | 3 | auto | 0.115785 | 1.500000 | 741.5 | 398461-398461 |
| llvm-9.0.0-9.0.1 | weld-fast_apply | 3 | auto | 0.116180 | 1.437500 | 744.6 | 734922-734922 |
| llvm-9.0.0-9.0.1 | weld-max_apply | 3 | auto | 0.112286 | 1.453125 | 741.6 | 379185-379185 |
| llvm-9.0.0-9.0.1 | weld-mem_apply | 3 | auto | 0.573658 | 0.562500 | 19.6 | 398461-398461 |
| llvm-9.0.0-9.0.1 | hdiffz_apply | 3 | 1 | 0.379323 | 0.375000 | 15.7 | 524498-524498 |
| llvm-9.0.0-9.0.1 | hdiffz-fast_apply | 3 | 1 | 0.361475 | 0.359375 | 20.6 | 941300-941300 |
| llvm-9.0.0-9.0.1 | hdiffz-max_apply | 3 | 1 | 0.399685 | 0.390625 | 15.8 | 490392-490392 |
| llvm-9.0.0-9.0.1 | bidiff_apply | 3 | 1 | 0.573584 | 0.562500 | 741.5 | 1219642-1219642 |
| llvm-9.0.0-9.0.1 | bidiff-max_apply | 3 | 1 | 0.568551 | 0.562500 | 741.3 | 975824-975824 |
| llvm-9.0.0-9.0.1 | hdiffz_apply_t2 | 3 | 2 | 0.392255 | 0.484375 | 16.1 | 524498-524498 |
| llvm-9.0.0-9.0.1 | hdiffz_apply_t3 | 3 | 3 | 0.383863 | 0.515625 | 16.1 | 524498-524498 |
| llvm-9.0.0-9.0.1 | hdiffz_apply_t4 | 3 | 4 | 0.387157 | 0.484375 | 16.1 | 524498-524498 |
| llvm-9.0.0-9.0.1 | hdiffz_apply_t5 | 3 | 5 | 0.400573 | 0.515625 | 16.1 | 524498-524498 |
| llvm-9.0.0-9.0.1 | hdiffz-fast_apply_t2 | 3 | 2 | 0.386843 | 0.500000 | 21.0 | 941300-941300 |
| llvm-9.0.0-9.0.1 | hdiffz-fast_apply_t3 | 3 | 3 | 0.392383 | 0.484375 | 21.0 | 941300-941300 |
| llvm-9.0.0-9.0.1 | hdiffz-fast_apply_t4 | 3 | 4 | 0.390137 | 0.484375 | 21.0 | 941300-941300 |
| llvm-9.0.0-9.0.1 | hdiffz-fast_apply_t5 | 3 | 5 | 0.388383 | 0.562500 | 21.0 | 941300-941300 |
| llvm-9.0.0-9.0.1 | hdiffz-max_apply_t2 | 3 | 2 | 0.412421 | 0.484375 | 16.2 | 490392-490392 |
| llvm-9.0.0-9.0.1 | hdiffz-max_apply_t3 | 3 | 3 | 0.420435 | 0.500000 | 16.2 | 490392-490392 |
| llvm-9.0.0-9.0.1 | hdiffz-max_apply_t4 | 3 | 4 | 0.416950 | 0.515625 | 16.2 | 490392-490392 |
| llvm-9.0.0-9.0.1 | hdiffz-max_apply_t5 | 3 | 5 | 0.424779 | 0.500000 | 16.2 | 490392-490392 |
| llvm-9.0.0-9.0.1 | bidiff_apply_t20 | 3 | 20 | 0.187886 | 1.859375 | 758.4 | 1219642-1219642 |
| llvm-9.0.0-9.0.1 | bidiff-max_apply_t20 | 3 | 20 | 0.180609 | 1.656250 | 758.0 | 975824-975824 |
| llvm-9.0.0-9.0.1 | zstd_apply | 1 | 1 | 0.428222 | 0.562500 | 740.0 | 1064174-1064174 |
| llvm-9.0.0-9.0.1 | zstd-fast_apply | 1 | 1 | 0.448694 | 0.593750 | 740.1 | 1559251-1559251 |
| llvm-9.0.0-9.0.1 | zstd-max_apply | 1 | 1 | 0.440784 | 0.609375 | 739.8 | 795248-795248 |
| llvm-9.0.0-9.0.1 | xdelta3_apply | 1 | 1 | 3.304671 | 3.312500 | 90.5 | 36317654-36317654 |
| llvm-9.0.0-9.0.1 | xdelta3-fast_apply | 1 | 1 | 4.374075 | 4.375000 | 90.2 | 53428789-53428789 |
| llvm-9.0.0-9.0.1 | xdelta3-max_apply | 1 | 1 | 0.789441 | 0.781250 | 526.4 | 902348-902348 |
| llvm-9.0.0-9.0.1 | bsdiff_apply | 1 | 1 | 1.976147 | 1.828125 | 1114.8 | 360898-360898 |
| wordpress-5.3.1-5.3.2 | weld_diff_t20 | 3 | 20 | 0.057558 | 0.359375 | 100.4 | 2819-2819 |
| wordpress-5.3.1-5.3.2 | weld-fast_diff_t20 | 3 | 20 | 0.042912 | 0.390625 | 98.6 | 3225-3225 |
| wordpress-5.3.1-5.3.2 | weld-max_diff_t20 | 3 | 20 | 0.091645 | 0.734375 | 108.8 | 2628-2628 |
| wordpress-5.3.1-5.3.2 | hdiffz_diff_t20 | 3 | 20 | 0.171442 | 0.281250 | 15.7 | 4261-4261 |
| wordpress-5.3.1-5.3.2 | hdiffz-fast_diff_t20 | 3 | 20 | 0.093168 | 0.203125 | 25.3 | 3971-3971 |
| wordpress-5.3.1-5.3.2 | hdiffz-max_diff_t20 | 3 | 20 | 0.154821 | 0.203125 | 16.3 | 3929-3929 |
| wordpress-5.3.1-5.3.2 | bidiff_diff_t20 | 3 | 20 | 0.068007 | 0.640625 | 133.0 | 11091-11091 |
| wordpress-5.3.1-5.3.2 | bidiff-max_diff_t20 | 3 | 20 | 0.167786 | 0.468750 | 164.7 | 10559-10559 |
| wordpress-5.3.1-5.3.2 | zstd_diff_t1 | 1 | 1 | 13.635459 | 13.578125 | 206.0 | 11247-11247 |
| wordpress-5.3.1-5.3.2 | zstd-fast_diff_t1 | 1 | 1 | 0.100930 | 0.109375 | 98.2 | 20525-20525 |
| wordpress-5.3.1-5.3.2 | zstd-max_diff_t1 | 1 | 1 | 22.116577 | 22.046875 | 766.0 | 10169-10169 |
| wordpress-5.3.1-5.3.2 | xdelta3_diff_t1 | 1 | 1 | 0.322779 | 0.328125 | 401.1 | 5108-5108 |
| wordpress-5.3.1-5.3.2 | xdelta3-fast_diff_t1 | 1 | 1 | 0.132582 | 0.125000 | 159.8 | 7931-7931 |
| wordpress-5.3.1-5.3.2 | xdelta3-max_diff_t1 | 1 | 1 | 0.321522 | 0.312500 | 401.1 | 5108-5108 |
| wordpress-5.3.1-5.3.2 | bsdiff_diff_t1 | 1 | 1 | 18.095867 | 18.031250 | 806.6 | 3235-3235 |
| wordpress-5.3.1-5.3.2 | weld_apply | 3 | auto | 0.024942 | 0.125000 | 93.7 | 2819-2819 |
| wordpress-5.3.1-5.3.2 | weld-fast_apply | 3 | auto | 0.024517 | 0.218750 | 93.7 | 3225-3225 |
| wordpress-5.3.1-5.3.2 | weld-max_apply | 3 | auto | 0.025042 | 0.109375 | 93.7 | 2628-2628 |
| wordpress-5.3.1-5.3.2 | weld-mem_apply | 3 | auto | 0.025294 | 0.140625 | 93.7 | 2819-2819 |
| wordpress-5.3.1-5.3.2 | hdiffz_apply | 3 | 1 | 0.041255 | 0.031250 | 12.0 | 4261-4261 |
| wordpress-5.3.1-5.3.2 | hdiffz-fast_apply | 3 | 1 | 0.040775 | 0.046875 | 12.1 | 3971-3971 |
| wordpress-5.3.1-5.3.2 | hdiffz-max_apply | 3 | 1 | 0.042281 | 0.031250 | 12.4 | 3929-3929 |
| wordpress-5.3.1-5.3.2 | bidiff_apply | 3 | 1 | 0.077613 | 0.078125 | 95.9 | 11091-11091 |
| wordpress-5.3.1-5.3.2 | bidiff-max_apply | 3 | 1 | 0.076456 | 0.078125 | 95.9 | 10559-10559 |
| wordpress-5.3.1-5.3.2 | hdiffz_apply_t2 | 3 | 2 | 0.040579 | 0.046875 | 12.3 | 4261-4261 |
| wordpress-5.3.1-5.3.2 | hdiffz_apply_t3 | 3 | 3 | 0.040258 | 0.046875 | 12.4 | 4261-4261 |
| wordpress-5.3.1-5.3.2 | hdiffz_apply_t4 | 3 | 4 | 0.042562 | 0.062500 | 12.3 | 4261-4261 |
| wordpress-5.3.1-5.3.2 | hdiffz_apply_t5 | 3 | 5 | 0.043010 | 0.062500 | 12.3 | 4261-4261 |
| wordpress-5.3.1-5.3.2 | hdiffz-fast_apply_t2 | 3 | 2 | 0.041095 | 0.046875 | 12.4 | 3971-3971 |
| wordpress-5.3.1-5.3.2 | hdiffz-fast_apply_t3 | 3 | 3 | 0.040009 | 0.046875 | 12.4 | 3971-3971 |
| wordpress-5.3.1-5.3.2 | hdiffz-fast_apply_t4 | 3 | 4 | 0.042396 | 0.046875 | 12.4 | 3971-3971 |
| wordpress-5.3.1-5.3.2 | hdiffz-fast_apply_t5 | 3 | 5 | 0.039205 | 0.046875 | 12.4 | 3971-3971 |
| wordpress-5.3.1-5.3.2 | hdiffz-max_apply_t2 | 3 | 2 | 0.042894 | 0.046875 | 12.7 | 3929-3929 |
| wordpress-5.3.1-5.3.2 | hdiffz-max_apply_t3 | 3 | 3 | 0.042460 | 0.062500 | 12.7 | 3929-3929 |
| wordpress-5.3.1-5.3.2 | hdiffz-max_apply_t4 | 3 | 4 | 0.042565 | 0.062500 | 12.7 | 3929-3929 |
| wordpress-5.3.1-5.3.2 | hdiffz-max_apply_t5 | 3 | 5 | 0.041802 | 0.046875 | 12.7 | 3929-3929 |
| wordpress-5.3.1-5.3.2 | bidiff_apply_t20 | 3 | 20 | 0.038047 | 0.312500 | 110.6 | 11091-11091 |
| wordpress-5.3.1-5.3.2 | bidiff-max_apply_t20 | 3 | 20 | 0.037733 | 0.328125 | 111.3 | 10559-10559 |
| wordpress-5.3.1-5.3.2 | zstd_apply | 1 | 1 | 0.068589 | 0.062500 | 93.6 | 11247-11247 |
| wordpress-5.3.1-5.3.2 | zstd-fast_apply | 1 | 1 | 0.068529 | 0.062500 | 93.6 | 20525-20525 |
| wordpress-5.3.1-5.3.2 | zstd-max_apply | 1 | 1 | 0.069684 | 0.046875 | 93.6 | 10169-10169 |
| wordpress-5.3.1-5.3.2 | xdelta3_apply | 1 | 1 | 0.093870 | 0.078125 | 76.7 | 5108-5108 |
| wordpress-5.3.1-5.3.2 | xdelta3-fast_apply | 1 | 1 | 0.092407 | 0.078125 | 76.7 | 7931-7931 |
| wordpress-5.3.1-5.3.2 | xdelta3-max_apply | 1 | 1 | 0.094793 | 0.078125 | 76.7 | 5108-5108 |
| wordpress-5.3.1-5.3.2 | bsdiff_apply | 1 | 1 | 0.264131 | 0.234375 | 146.9 | 3235-3235 |
| zstd-1.4.2-1.4.3 | weld_diff_t20 | 3 | 20 | 0.043205 | 0.078125 | 25.8 | 5408-5408 |
| zstd-1.4.2-1.4.3 | weld-fast_diff_t20 | 3 | 20 | 0.024249 | 0.015625 | 20.7 | 5775-5775 |
| zstd-1.4.2-1.4.3 | weld-max_diff_t20 | 3 | 20 | 0.083430 | 0.515625 | 36.6 | 5349-5349 |
| zstd-1.4.2-1.4.3 | hdiffz_diff_t20 | 3 | 20 | 0.066815 | 0.093750 | 13.6 | 6608-6608 |
| zstd-1.4.2-1.4.3 | hdiffz-fast_diff_t20 | 3 | 20 | 0.041105 | 0.046875 | 13.1 | 9485-9485 |
| zstd-1.4.2-1.4.3 | hdiffz-max_diff_t20 | 3 | 20 | 0.064197 | 0.093750 | 13.9 | 6231-6231 |
| zstd-1.4.2-1.4.3 | bidiff_diff_t20 | 3 | 20 | 0.031396 | 0.109375 | 29.7 | 14915-14915 |
| zstd-1.4.2-1.4.3 | bidiff-max_diff_t20 | 3 | 20 | 0.153628 | 0.343750 | 61.5 | 12153-12153 |
| zstd-1.4.2-1.4.3 | zstd_diff_t1 | 1 | 1 | 2.239211 | 2.250000 | 103.6 | 11704-11704 |
| zstd-1.4.2-1.4.3 | zstd-fast_diff_t1 | 1 | 1 | 0.041234 | 0.046875 | 20.2 | 23309-23309 |
| zstd-1.4.2-1.4.3 | zstd-max_diff_t1 | 1 | 1 | 2.537633 | 2.515625 | 279.6 | 9685-9685 |
| zstd-1.4.2-1.4.3 | xdelta3_diff_t1 | 1 | 1 | 0.075760 | 0.062500 | 88.6 | 9966-9966 |
| zstd-1.4.2-1.4.3 | xdelta3-fast_diff_t1 | 1 | 1 | 0.046358 | 0.031250 | 56.9 | 22680-22680 |
| zstd-1.4.2-1.4.3 | xdelta3-max_diff_t1 | 1 | 1 | 0.075694 | 0.062500 | 88.6 | 9966-9966 |
| zstd-1.4.2-1.4.3 | bsdiff_diff_t1 | 1 | 1 | 1.954595 | 1.921875 | 136.5 | 6643-6643 |
| zstd-1.4.2-1.4.3 | weld_apply | 3 | auto | 0.016079 | 0.078125 | 18.9 | 5408-5408 |
| zstd-1.4.2-1.4.3 | weld-fast_apply | 3 | auto | 0.016377 | 0.015625 | 18.9 | 5775-5775 |
| zstd-1.4.2-1.4.3 | weld-max_apply | 3 | auto | 0.017485 | 0.015625 | 18.9 | 5349-5349 |
| zstd-1.4.2-1.4.3 | weld-mem_apply | 3 | auto | 0.016986 | 0.000000 | 18.9 | 5408-5408 |
| zstd-1.4.2-1.4.3 | hdiffz_apply | 3 | 1 | 0.018186 | 0.015625 | 11.9 | 6608-6608 |
| zstd-1.4.2-1.4.3 | hdiffz-fast_apply | 3 | 1 | 0.017052 | 0.015625 | 11.9 | 9485-9485 |
| zstd-1.4.2-1.4.3 | hdiffz-max_apply | 3 | 1 | 0.018945 | 0.015625 | 12.3 | 6231-6231 |
| zstd-1.4.2-1.4.3 | bidiff_apply | 3 | 1 | 0.026248 | 0.015625 | 21.5 | 14915-14915 |
| zstd-1.4.2-1.4.3 | bidiff-max_apply | 3 | 1 | 0.028058 | 0.015625 | 21.4 | 12153-12153 |
| zstd-1.4.2-1.4.3 | hdiffz_apply_t2 | 3 | 2 | 0.017065 | 0.015625 | 12.4 | 6608-6608 |
| zstd-1.4.2-1.4.3 | hdiffz_apply_t3 | 3 | 3 | 0.018186 | 0.015625 | 12.4 | 6608-6608 |
| zstd-1.4.2-1.4.3 | hdiffz_apply_t4 | 3 | 4 | 0.016786 | 0.031250 | 12.4 | 6608-6608 |
| zstd-1.4.2-1.4.3 | hdiffz_apply_t5 | 3 | 5 | 0.016008 | 0.031250 | 12.4 | 6608-6608 |
| zstd-1.4.2-1.4.3 | hdiffz-fast_apply_t2 | 3 | 2 | 0.017438 | 0.015625 | 12.4 | 9485-9485 |
| zstd-1.4.2-1.4.3 | hdiffz-fast_apply_t3 | 3 | 3 | 0.017060 | 0.031250 | 12.4 | 9485-9485 |
| zstd-1.4.2-1.4.3 | hdiffz-fast_apply_t4 | 3 | 4 | 0.018308 | 0.015625 | 12.4 | 9485-9485 |
| zstd-1.4.2-1.4.3 | hdiffz-fast_apply_t5 | 3 | 5 | 0.017249 | 0.015625 | 12.4 | 9485-9485 |
| zstd-1.4.2-1.4.3 | hdiffz-max_apply_t2 | 3 | 2 | 0.019940 | 0.015625 | 12.8 | 6231-6231 |
| zstd-1.4.2-1.4.3 | hdiffz-max_apply_t3 | 3 | 3 | 0.017168 | 0.000000 | 12.6 | 6231-6231 |
| zstd-1.4.2-1.4.3 | hdiffz-max_apply_t4 | 3 | 4 | 0.017457 | 0.015625 | 12.6 | 6231-6231 |
| zstd-1.4.2-1.4.3 | hdiffz-max_apply_t5 | 3 | 5 | 0.017427 | 0.015625 | 12.6 | 6231-6231 |
| zstd-1.4.2-1.4.3 | bidiff_apply_t20 | 3 | 20 | 0.023184 | 0.015625 | 28.6 | 14915-14915 |
| zstd-1.4.2-1.4.3 | bidiff-max_apply_t20 | 3 | 20 | 0.021601 | 0.015625 | 28.7 | 12153-12153 |
| zstd-1.4.2-1.4.3 | zstd_apply | 1 | 1 | 0.028246 | 0.015625 | 19.1 | 11704-11704 |
| zstd-1.4.2-1.4.3 | zstd-fast_apply | 1 | 1 | 0.029777 | 0.015625 | 19.1 | 23309-23309 |
| zstd-1.4.2-1.4.3 | zstd-max_apply | 1 | 1 | 0.027553 | 0.031250 | 19.1 | 9685-9685 |
| zstd-1.4.2-1.4.3 | xdelta3_apply | 1 | 1 | 0.025926 | 0.031250 | 19.6 | 9966-9966 |
| zstd-1.4.2-1.4.3 | xdelta3-fast_apply | 1 | 1 | 0.025774 | 0.031250 | 19.7 | 22680-22680 |
| zstd-1.4.2-1.4.3 | xdelta3-max_apply | 1 | 1 | 0.026492 | 0.015625 | 19.7 | 9966-9966 |
| zstd-1.4.2-1.4.3 | bsdiff_apply | 1 | 1 | 0.078156 | 0.062500 | 32.5 | 6643-6643 |
| wine-4.18-4.19 | weld_diff_t20 | 3 | 20 | 0.304339 | 2.671875 | 448.9 | 96286-96286 |
| wine-4.18-4.19 | weld-fast_diff_t20 | 3 | 20 | 0.129546 | 1.687500 | 424.3 | 108267-108267 |
| wine-4.18-4.19 | weld-max_diff_t20 | 3 | 20 | 0.833441 | 11.218750 | 623.4 | 87760-87760 |
| wine-4.18-4.19 | hdiffz_diff_t20 | 3 | 20 | 1.123934 | 2.718750 | 33.1 | 109153-109153 |
| wine-4.18-4.19 | hdiffz-fast_diff_t20 | 3 | 20 | 0.603074 | 2.765625 | 62.0 | 147629-147629 |
| wine-4.18-4.19 | hdiffz-max_diff_t20 | 3 | 20 | 0.892949 | 2.703125 | 34.2 | 105176-105176 |
| wine-4.18-4.19 | bidiff_diff_t20 | 3 | 20 | 0.235829 | 2.078125 | 543.6 | 254538-254538 |
| wine-4.18-4.19 | bidiff-max_diff_t20 | 3 | 20 | 1.603160 | 3.375000 | 575.4 | 208422-208422 |
| wine-4.18-4.19 | zstd_diff_t1 | 1 | 1 | 37.274017 | 37.218750 | 616.8 | 266544-266544 |
| wine-4.18-4.19 | zstd-fast_diff_t1 | 1 | 1 | 0.412328 | 0.406250 | 425.0 | 468528-468528 |
| wine-4.18-4.19 | zstd-max_diff_t1 | 1 | 1 | 139.688658 | 139.312500 | 1177.2 | 189926-189926 |
| wine-4.18-4.19 | xdelta3_diff_t1 | 1 | 1 | 1.416741 | 1.406250 | 403.2 | 178441-178441 |
| wine-4.18-4.19 | xdelta3-fast_diff_t1 | 1 | 1 | 0.649569 | 0.656250 | 162.5 | 413735-413735 |
| wine-4.18-4.19 | xdelta3-max_diff_t1 | 1 | 1 | 1.671087 | 1.640625 | 1363.2 | 177751-177751 |
| wine-4.18-4.19 | bsdiff_diff_t1 | 1 | 1 | 95.196209 | 94.937500 | 3633.3 | 112558-112558 |
| wine-4.18-4.19 | weld_apply | 3 | auto | 0.067143 | 0.703125 | 408.6 | 96286-96286 |
| wine-4.18-4.19 | weld-fast_apply | 3 | auto | 0.066747 | 0.812500 | 408.6 | 108267-108267 |
| wine-4.18-4.19 | weld-max_apply | 3 | auto | 0.069438 | 0.796875 | 408.4 | 87760-87760 |
| wine-4.18-4.19 | weld-mem_apply | 3 | auto | 0.068987 | 0.750000 | 408.6 | 96286-96286 |
| wine-4.18-4.19 | hdiffz_apply | 3 | 1 | 0.167965 | 0.156250 | 13.2 | 109153-109153 |
| wine-4.18-4.19 | hdiffz-fast_apply | 3 | 1 | 0.168612 | 0.156250 | 13.1 | 147629-147629 |
| wine-4.18-4.19 | hdiffz-max_apply | 3 | 1 | 0.169398 | 0.171875 | 13.3 | 105176-105176 |
| wine-4.18-4.19 | bidiff_apply | 3 | 1 | 0.302561 | 0.296875 | 410.4 | 254538-254538 |
| wine-4.18-4.19 | bidiff-max_apply | 3 | 1 | 0.300912 | 0.296875 | 410.3 | 208422-208422 |
| wine-4.18-4.19 | hdiffz_apply_t2 | 3 | 2 | 0.176429 | 0.234375 | 13.6 | 109153-109153 |
| wine-4.18-4.19 | hdiffz_apply_t3 | 3 | 3 | 0.173432 | 0.218750 | 13.6 | 109153-109153 |
| wine-4.18-4.19 | hdiffz_apply_t4 | 3 | 4 | 0.175021 | 0.250000 | 13.6 | 109153-109153 |
| wine-4.18-4.19 | hdiffz_apply_t5 | 3 | 5 | 0.171914 | 0.234375 | 13.6 | 109153-109153 |
| wine-4.18-4.19 | hdiffz-fast_apply_t2 | 3 | 2 | 0.182611 | 0.234375 | 13.6 | 147629-147629 |
| wine-4.18-4.19 | hdiffz-fast_apply_t3 | 3 | 3 | 0.180553 | 0.203125 | 13.6 | 147629-147629 |
| wine-4.18-4.19 | hdiffz-fast_apply_t4 | 3 | 4 | 0.181198 | 0.234375 | 13.6 | 147629-147629 |
| wine-4.18-4.19 | hdiffz-fast_apply_t5 | 3 | 5 | 0.180924 | 0.218750 | 13.6 | 147629-147629 |
| wine-4.18-4.19 | hdiffz-max_apply_t2 | 3 | 2 | 0.182018 | 0.281250 | 13.7 | 105176-105176 |
| wine-4.18-4.19 | hdiffz-max_apply_t3 | 3 | 3 | 0.180354 | 0.250000 | 13.7 | 105176-105176 |
| wine-4.18-4.19 | hdiffz-max_apply_t4 | 3 | 4 | 0.176006 | 0.218750 | 13.7 | 105176-105176 |
| wine-4.18-4.19 | hdiffz-max_apply_t5 | 3 | 5 | 0.178711 | 0.187500 | 13.7 | 105176-105176 |
| wine-4.18-4.19 | bidiff_apply_t20 | 3 | 20 | 0.104673 | 1.187500 | 426.5 | 254538-254538 |
| wine-4.18-4.19 | bidiff-max_apply_t20 | 3 | 20 | 0.101928 | 0.968750 | 426.3 | 208422-208422 |
| wine-4.18-4.19 | zstd_apply | 1 | 1 | 0.277564 | 0.265625 | 408.0 | 266544-266544 |
| wine-4.18-4.19 | zstd-fast_apply | 1 | 1 | 0.247444 | 0.312500 | 409.2 | 468528-468528 |
| wine-4.18-4.19 | zstd-max_apply | 1 | 1 | 0.256497 | 0.234375 | 407.9 | 189926-189926 |
| wine-4.18-4.19 | xdelta3_apply | 1 | 1 | 0.373136 | 0.359375 | 77.2 | 178441-178441 |
| wine-4.18-4.19 | xdelta3-fast_apply | 1 | 1 | 0.390612 | 0.390625 | 77.7 | 413735-413735 |
| wine-4.18-4.19 | xdelta3-max_apply | 1 | 1 | 0.379279 | 0.375000 | 269.4 | 177751-177751 |
| wine-4.18-4.19 | bsdiff_apply | 1 | 1 | 1.052789 | 1.000000 | 618.8 | 112558-112558 |
| firefox-71b11-71b12 | weld_diff_t20 | 3 | 20 | 3.840495 | 37.046875 | 1170.4 | 3267510-3267510 |
| firefox-71b11-71b12 | weld-fast_diff_t20 | 3 | 20 | 0.358227 | 4.968750 | 566.2 | 8661256-8661256 |
| firefox-71b11-71b12 | weld-max_diff_t20 | 3 | 20 | 13.549765 | 154.078125 | 1596.4 | 2889107-2889107 |
| firefox-71b11-71b12 | hdiffz_diff_t20 | 3 | 20 | 12.743255 | 43.625000 | 629.5 | 7153219-7153219 |
| firefox-71b11-71b12 | hdiffz-fast_diff_t20 | 3 | 20 | 2.163526 | 7.031250 | 104.8 | 27664863-27664863 |
| firefox-71b11-71b12 | hdiffz-max_diff_t20 | 3 | 20 | 11.345631 | 45.031250 | 630.5 | 6365216-6365216 |
| firefox-71b11-71b12 | bidiff_diff_t20 | 3 | 20 | 0.602092 | 5.515625 | 539.2 | 11380223-11380223 |
| firefox-71b11-71b12 | bidiff-max_diff_t20 | 3 | 20 | 44.567837 | 49.218750 | 570.1 | 8711336-8711336 |
| firefox-71b11-71b12 | zstd_diff_t1 | 1 | 1 | 83.030330 | 82.765625 | 625.4 | 17794687-17794687 |
| firefox-71b11-71b12 | zstd-fast_diff_t1 | 1 | 1 | 0.824659 | 0.890625 | 421.0 | 32363229-32363229 |
| firefox-71b11-71b12 | zstd-max_diff_t1 | 1 | 1 | 235.957277 | 234.875000 | 1189.2 | 11461871-11461871 |
| firefox-71b11-71b12 | xdelta3_diff_t1 | 1 | 1 | 27.097584 | 27.015625 | 412.9 | 19874146-19874146 |
| firefox-71b11-71b12 | xdelta3-fast_diff_t1 | 1 | 1 | 10.541687 | 10.515625 | 171.9 | 30969186-30969186 |
| firefox-71b11-71b12 | xdelta3-max_diff_t1 | 1 | 1 | 26.373969 | 26.296875 | 1372.1 | 16534823-16534823 |
| firefox-71b11-71b12 | bsdiff_diff_t1 | 1 | 1 | 113.862180 | 113.375000 | 3572.3 | 8175651-8175651 |
| firefox-71b11-71b12 | weld_apply | 3 | auto | 0.159019 | 1.906250 | 458.6 | 3267510-3267510 |
| firefox-71b11-71b12 | weld-fast_apply | 3 | auto | 0.073510 | 0.781250 | 428.4 | 8661256-8661256 |
| firefox-71b11-71b12 | weld-max_apply | 3 | auto | 0.167385 | 1.984375 | 467.6 | 2889107-2889107 |
| firefox-71b11-71b12 | weld-mem_apply | 3 | auto | 0.345763 | 1.750000 | 285.6 | 3267510-3267510 |
| firefox-71b11-71b12 | hdiffz_apply | 3 | 1 | 0.324628 | 0.328125 | 21.0 | 7153219-7153219 |
| firefox-71b11-71b12 | hdiffz-fast_apply | 3 | 1 | 0.358557 | 0.359375 | 21.1 | 27664863-27664863 |
| firefox-71b11-71b12 | hdiffz-max_apply | 3 | 1 | 0.684685 | 0.671875 | 28.8 | 6365216-6365216 |
| firefox-71b11-71b12 | bidiff_apply | 3 | 1 | 0.376450 | 0.390625 | 414.1 | 11380223-11380223 |
| firefox-71b11-71b12 | bidiff-max_apply | 3 | 1 | 0.351871 | 0.343750 | 411.6 | 8711336-8711336 |
| firefox-71b11-71b12 | hdiffz_apply_t2 | 3 | 2 | 0.335936 | 0.390625 | 21.5 | 7153219-7153219 |
| firefox-71b11-71b12 | hdiffz_apply_t3 | 3 | 3 | 0.337625 | 0.437500 | 21.5 | 7153219-7153219 |
| firefox-71b11-71b12 | hdiffz_apply_t4 | 3 | 4 | 0.336094 | 0.421875 | 21.4 | 7153219-7153219 |
| firefox-71b11-71b12 | hdiffz_apply_t5 | 3 | 5 | 0.344747 | 0.468750 | 21.4 | 7153219-7153219 |
| firefox-71b11-71b12 | hdiffz-fast_apply_t2 | 3 | 2 | 0.373667 | 0.453125 | 21.5 | 27664863-27664863 |
| firefox-71b11-71b12 | hdiffz-fast_apply_t3 | 3 | 3 | 0.365416 | 0.500000 | 21.6 | 27664863-27664863 |
| firefox-71b11-71b12 | hdiffz-fast_apply_t4 | 3 | 4 | 0.380082 | 0.531250 | 21.6 | 27664863-27664863 |
| firefox-71b11-71b12 | hdiffz-fast_apply_t5 | 3 | 5 | 0.375442 | 0.531250 | 21.6 | 27664863-27664863 |
| firefox-71b11-71b12 | hdiffz-max_apply_t2 | 3 | 2 | 0.684393 | 0.734375 | 29.3 | 6365216-6365216 |
| firefox-71b11-71b12 | hdiffz-max_apply_t3 | 3 | 3 | 0.597470 | 0.859375 | 29.3 | 6365216-6365216 |
| firefox-71b11-71b12 | hdiffz-max_apply_t4 | 3 | 4 | 0.615343 | 0.781250 | 29.2 | 6365216-6365216 |
| firefox-71b11-71b12 | hdiffz-max_apply_t5 | 3 | 5 | 0.608263 | 0.828125 | 29.2 | 6365216-6365216 |
| firefox-71b11-71b12 | bidiff_apply_t20 | 3 | 20 | 0.102768 | 0.968750 | 429.3 | 11380223-11380223 |
| firefox-71b11-71b12 | bidiff-max_apply_t20 | 3 | 20 | 0.102543 | 0.984375 | 425.8 | 8711336-8711336 |
| firefox-71b11-71b12 | zstd_apply | 1 | 1 | 0.315200 | 0.421875 | 403.1 | 17794687-17794687 |
| firefox-71b11-71b12 | zstd-fast_apply | 1 | 1 | 0.325683 | 0.453125 | 403.1 | 32363229-32363229 |
| firefox-71b11-71b12 | zstd-max_apply | 1 | 1 | 0.297499 | 0.437500 | 403.0 | 11461871-11461871 |
| firefox-71b11-71b12 | xdelta3_apply | 1 | 1 | 1.676832 | 1.671875 | 91.0 | 19874146-19874146 |
| firefox-71b11-71b12 | xdelta3-fast_apply | 1 | 1 | 2.351777 | 2.328125 | 92.4 | 30969186-30969186 |
| firefox-71b11-71b12 | xdelta3-max_apply | 1 | 1 | 1.459298 | 1.453125 | 283.0 | 16534823-16534823 |
| firefox-71b11-71b12 | bsdiff_apply | 1 | 1 | 1.681176 | 1.546875 | 610.8 | 8175651-8175651 |
| chrome-linux-120 | weld_diff_t20 | 3 | 20 | 4.355038 | 50.218750 | 1427.4 | 4034934-4034934 |
| chrome-linux-120 | weld-fast_diff_t20 | 3 | 20 | 0.477685 | 6.859375 | 616.2 | 19609506-19609506 |
| chrome-linux-120 | weld-max_diff_t20 | 3 | 20 | 12.459842 | 150.328125 | 1416.4 | 3740118-3740118 |
| chrome-linux-120 | hdiffz_diff_t20 | 3 | 20 | 27.391590 | 104.250000 | 1161.6 | 16576232-16576232 |
| chrome-linux-120 | hdiffz-fast_diff_t20 | 3 | 20 | 3.092815 | 12.031250 | 189.7 | 61911537-61911537 |
| chrome-linux-120 | hdiffz-max_diff_t20 | 3 | 20 | 24.572165 | 105.343750 | 1164.2 | 15458042-15458042 |
| chrome-linux-120 | bidiff_diff_t20 | 3 | 20 | 0.929849 | 10.640625 | 589.0 | 24508934-24508934 |
| chrome-linux-120 | bidiff-max_diff_t20 | 3 | 20 | 70.757824 | 79.640625 | 620.9 | 19954314-19954314 |
| chrome-linux-120 | zstd_diff_t1 | 1 | 1 | 142.281085 | 141.656250 | 678.4 | 39159711-39159711 |
| chrome-linux-120 | zstd-fast_diff_t1 | 1 | 1 | 1.371258 | 1.500000 | 470.0 | 71990620-71990620 |
| chrome-linux-120 | zstd-max_diff_t1 | 1 | 1 | 404.812940 | 403.515625 | 1255.7 | 24128440-24128440 |
| chrome-linux-120 | xdelta3_diff_t1 | 1 | 1 | 51.125613 | 51.000000 | 410.9 | 35849674-35849674 |
| chrome-linux-120 | xdelta3-fast_diff_t1 | 1 | 1 | 20.232093 | 20.218750 | 172.9 | 61305980-61305980 |
| chrome-linux-120 | xdelta3-max_diff_t1 | 1 | 1 | 54.882260 | 54.765625 | 1370.9 | 36155815-36155815 |
| chrome-linux-120 | bsdiff_diff_t1 | 1 | 1 | 161.820745 | 161.437500 | 4022.5 | 17554923-17554923 |
| chrome-linux-120 | weld_apply | 3 | auto | 0.240898 | 3.203125 | 679.2 | 4034934-4034934 |
| chrome-linux-120 | weld-fast_apply | 3 | auto | 0.088977 | 1.031250 | 509.9 | 19609506-19609506 |
| chrome-linux-120 | weld-max_apply | 3 | auto | 0.259207 | 3.484375 | 679.0 | 3740118-3740118 |
| chrome-linux-120 | weld-mem_apply | 3 | auto | 0.494977 | 2.828125 | 372.8 | 4034934-4034934 |
| chrome-linux-120 | hdiffz_apply | 3 | 1 | 0.623946 | 0.625000 | 20.9 | 16576232-16576232 |
| chrome-linux-120 | hdiffz-fast_apply | 3 | 1 | 0.552894 | 0.546875 | 21.1 | 61911537-61911537 |
| chrome-linux-120 | hdiffz-max_apply | 3 | 1 | 1.464096 | 1.453125 | 28.8 | 15458042-15458042 |
| chrome-linux-120 | bidiff_apply | 3 | 1 | 0.512018 | 0.500000 | 476.7 | 24508934-24508934 |
| chrome-linux-120 | bidiff-max_apply | 3 | 1 | 0.475399 | 0.468750 | 472.3 | 19954314-19954314 |
| chrome-linux-120 | hdiffz_apply_t2 | 3 | 2 | 0.635821 | 0.718750 | 21.5 | 16576232-16576232 |
| chrome-linux-120 | hdiffz_apply_t3 | 3 | 3 | 0.632757 | 0.781250 | 21.4 | 16576232-16576232 |
| chrome-linux-120 | hdiffz_apply_t4 | 3 | 4 | 0.636195 | 0.812500 | 21.5 | 16576232-16576232 |
| chrome-linux-120 | hdiffz_apply_t5 | 3 | 5 | 0.630190 | 0.765625 | 21.5 | 16576232-16576232 |
| chrome-linux-120 | hdiffz-fast_apply_t2 | 3 | 2 | 0.564282 | 0.671875 | 21.5 | 61911537-61911537 |
| chrome-linux-120 | hdiffz-fast_apply_t3 | 3 | 3 | 0.548880 | 0.703125 | 21.6 | 61911537-61911537 |
| chrome-linux-120 | hdiffz-fast_apply_t4 | 3 | 4 | 0.567761 | 0.796875 | 21.6 | 61911537-61911537 |
| chrome-linux-120 | hdiffz-fast_apply_t5 | 3 | 5 | 0.564032 | 0.796875 | 21.6 | 61911537-61911537 |
| chrome-linux-120 | hdiffz-max_apply_t2 | 3 | 2 | 1.467525 | 1.562500 | 29.2 | 15458042-15458042 |
| chrome-linux-120 | hdiffz-max_apply_t3 | 3 | 3 | 1.258257 | 1.656250 | 29.2 | 15458042-15458042 |
| chrome-linux-120 | hdiffz-max_apply_t4 | 3 | 4 | 1.293133 | 1.671875 | 29.2 | 15458042-15458042 |
| chrome-linux-120 | hdiffz-max_apply_t5 | 3 | 5 | 1.282348 | 1.609375 | 29.3 | 15458042-15458042 |
| chrome-linux-120 | bidiff_apply_t20 | 3 | 20 | 0.122259 | 1.281250 | 492.6 | 24508934-24508934 |
| chrome-linux-120 | bidiff-max_apply_t20 | 3 | 20 | 0.122337 | 1.265625 | 489.4 | 19954314-19954314 |
| chrome-linux-120 | zstd_apply | 1 | 1 | 0.443244 | 0.625000 | 453.1 | 39159711-39159711 |
| chrome-linux-120 | zstd-fast_apply | 1 | 1 | 0.460597 | 0.625000 | 453.2 | 71990620-71990620 |
| chrome-linux-120 | zstd-max_apply | 1 | 1 | 0.399168 | 0.609375 | 453.1 | 24128440-24128440 |
| chrome-linux-120 | xdelta3_apply | 1 | 1 | 2.805791 | 2.781250 | 89.5 | 35849674-35849674 |
| chrome-linux-120 | xdelta3-fast_apply | 1 | 1 | 4.328821 | 4.312500 | 94.2 | 61305980-61305980 |
| chrome-linux-120 | xdelta3-max_apply | 1 | 1 | 2.817744 | 2.796875 | 281.3 | 36155815-36155815 |
| chrome-linux-120 | bsdiff_apply | 1 | 1 | 2.442349 | 2.343750 | 697.8 | 17554923-17554923 |
| chrome-dll-120 | weld_diff_t20 | 3 | 20 | 4.901841 | 51.859375 | 1380.6 | 4918336-4918336 |
| chrome-dll-120 | weld-fast_diff_t20 | 3 | 20 | 0.514768 | 7.203125 | 628.0 | 22804829-22804829 |
| chrome-dll-120 | weld-max_diff_t20 | 3 | 20 | 9.888209 | 113.765625 | 1394.6 | 4614101-4614101 |
| chrome-dll-120 | hdiffz_diff_t20 | 3 | 20 | 27.726506 | 111.703125 | 1205.7 | 19597761-19597761 |
| chrome-dll-120 | hdiffz-fast_diff_t20 | 3 | 20 | 3.857697 | 13.421875 | 203.1 | 71391349-71391349 |
| chrome-dll-120 | hdiffz-max_diff_t20 | 3 | 20 | 26.648008 | 112.546875 | 1206.6 | 17537567-17537567 |
| chrome-dll-120 | bidiff_diff_t20 | 3 | 20 | 0.984027 | 10.937500 | 584.7 | 28158585-28158594 |
| chrome-dll-120 | bidiff-max_diff_t20 | 3 | 20 | 76.004116 | 84.953125 | 615.7 | 22472160-22472160 |
| chrome-dll-120 | zstd_diff_t1 | 1 | 1 | 151.852402 | 151.375000 | 674.0 | 41439342-41439342 |
| chrome-dll-120 | zstd-fast_diff_t1 | 1 | 1 | 1.495261 | 1.562500 | 466.8 | 81957040-81957040 |
| chrome-dll-120 | zstd-max_diff_t1 | 1 | 1 | 440.189710 | 439.109375 | 1256.3 | 28111942-28111942 |
| chrome-dll-120 | xdelta3_diff_t1 | 1 | 1 | 56.356913 | 56.218750 | 412.0 | 41956697-41956697 |
| chrome-dll-120 | xdelta3-fast_diff_t1 | 1 | 1 | 23.501888 | 23.484375 | 171.1 | 70819491-70819491 |
| chrome-dll-120 | xdelta3-max_diff_t1 | 1 | 1 | 61.025145 | 60.796875 | 1372.1 | 42079777-42079777 |
| chrome-dll-120 | bsdiff_diff_t1 | 1 | 1 | 168.338722 | 167.812500 | 3974.6 | 22613533-22613533 |
| chrome-dll-120 | weld_apply | 3 | auto | 0.287023 | 3.531250 | 708.9 | 4918336-4918336 |
| chrome-dll-120 | weld-fast_apply | 3 | auto | 0.090190 | 1.093750 | 512.0 | 22804829-22804829 |
| chrome-dll-120 | weld-max_apply | 3 | auto | 0.312188 | 3.796875 | 708.6 | 4614101-4614101 |
| chrome-dll-120 | weld-mem_apply | 3 | auto | 0.501727 | 3.296875 | 388.8 | 4918336-4918336 |
| chrome-dll-120 | hdiffz_apply | 3 | 1 | 0.727354 | 0.718750 | 18.2 | 19597761-19597761 |
| chrome-dll-120 | hdiffz-fast_apply | 3 | 1 | 0.624893 | 0.625000 | 21.1 | 71391349-71391349 |
| chrome-dll-120 | hdiffz-max_apply | 3 | 1 | 1.679050 | 1.656250 | 25.9 | 17537567-17537567 |
| chrome-dll-120 | bidiff_apply | 3 | 1 | 0.523892 | 0.515625 | 475.5 | 28158585-28158585 |
| chrome-dll-120 | bidiff-max_apply | 3 | 1 | 0.480547 | 0.484375 | 470.0 | 22472160-22472160 |
| chrome-dll-120 | hdiffz_apply_t2 | 3 | 2 | 0.730344 | 0.812500 | 18.7 | 19597761-19597761 |
| chrome-dll-120 | hdiffz_apply_t3 | 3 | 3 | 0.730628 | 0.890625 | 18.9 | 19597761-19597761 |
| chrome-dll-120 | hdiffz_apply_t4 | 3 | 4 | 0.738606 | 0.890625 | 19.1 | 19597761-19597761 |
| chrome-dll-120 | hdiffz_apply_t5 | 3 | 5 | 0.735774 | 0.890625 | 19.1 | 19597761-19597761 |
| chrome-dll-120 | hdiffz-fast_apply_t2 | 3 | 2 | 0.635346 | 0.703125 | 21.5 | 71391349-71391349 |
| chrome-dll-120 | hdiffz-fast_apply_t3 | 3 | 3 | 0.617314 | 0.812500 | 21.6 | 71391349-71391349 |
| chrome-dll-120 | hdiffz-fast_apply_t4 | 3 | 4 | 0.649669 | 0.843750 | 21.6 | 71391349-71391349 |
| chrome-dll-120 | hdiffz-fast_apply_t5 | 3 | 5 | 0.630092 | 0.781250 | 21.6 | 71391349-71391349 |
| chrome-dll-120 | hdiffz-max_apply_t2 | 3 | 2 | 1.685628 | 1.796875 | 26.5 | 17537567-17537567 |
| chrome-dll-120 | hdiffz-max_apply_t3 | 3 | 3 | 1.436420 | 1.875000 | 26.7 | 17537567-17537567 |
| chrome-dll-120 | hdiffz-max_apply_t4 | 3 | 4 | 1.489793 | 1.828125 | 26.8 | 17537567-17537567 |
| chrome-dll-120 | hdiffz-max_apply_t5 | 3 | 5 | 1.488017 | 1.953125 | 26.8 | 17537567-17537567 |
| chrome-dll-120 | bidiff_apply_t20 | 3 | 20 | 0.124379 | 1.265625 | 486.6 | 28158585-28158585 |
| chrome-dll-120 | bidiff-max_apply_t20 | 3 | 20 | 0.120993 | 1.265625 | 481.5 | 22472160-22472160 |
| chrome-dll-120 | zstd_apply | 1 | 1 | 0.484940 | 0.671875 | 448.3 | 41439342-41439342 |
| chrome-dll-120 | zstd-fast_apply | 1 | 1 | 0.491841 | 0.625000 | 448.5 | 81957040-81957040 |
| chrome-dll-120 | zstd-max_apply | 1 | 1 | 0.436775 | 0.687500 | 448.4 | 28111942-28111942 |
| chrome-dll-120 | xdelta3_apply | 1 | 1 | 3.189601 | 3.187500 | 91.8 | 41956697-41956697 |
| chrome-dll-120 | xdelta3-fast_apply | 1 | 1 | 4.943525 | 4.937500 | 94.3 | 70819491-70819491 |
| chrome-dll-120 | xdelta3-max_apply | 1 | 1 | 3.206345 | 3.187500 | 283.1 | 42079777-42079777 |
| chrome-dll-120 | bsdiff_apply | 1 | 1 | 2.733144 | 2.609375 | 681.8 | 22613533-22613533 |
| courgette-setup | weld_diff_t20 | 3 | 20 | 0.059869 | 0.062500 | 12.4 | 6814-6814 |
| courgette-setup | weld-fast_diff_t20 | 3 | 20 | 0.021409 | 0.015625 | 10.9 | 33608-33608 |
| courgette-setup | weld-max_diff_t20 | 3 | 20 | 0.126832 | 0.156250 | 23.6 | 6263-6263 |
| courgette-setup | hdiffz_diff_t20 | 3 | 20 | 0.068721 | 0.046875 | 8.3 | 31385-31385 |
| courgette-setup | hdiffz-fast_diff_t20 | 3 | 20 | 0.030352 | 0.015625 | 8.4 | 136061-136061 |
| courgette-setup | hdiffz-max_diff_t20 | 3 | 20 | 0.068909 | 0.265625 | 8.9 | 28204-28204 |
| courgette-setup | bidiff_diff_t20 | 3 | 20 | 0.029316 | 0.015625 | 13.6 | 40137-40137 |
| courgette-setup | bidiff-max_diff_t20 | 3 | 20 | 0.269381 | 0.265625 | 29.5 | 32429-32429 |
| courgette-setup | zstd_diff_t1 | 1 | 1 | 0.261183 | 0.265625 | 40.0 | 38279-38279 |
| courgette-setup | zstd-fast_diff_t1 | 1 | 1 | 0.031709 | 0.015625 | 7.9 | 46338-46338 |
| courgette-setup | zstd-max_diff_t1 | 1 | 1 | 0.442906 | 0.421875 | 40.1 | 38232-38232 |
| courgette-setup | xdelta3_diff_t1 | 1 | 1 | 0.068604 | 0.062500 | 20.2 | 56538-56538 |
| courgette-setup | xdelta3-fast_diff_t1 | 1 | 1 | 0.041384 | 0.031250 | 14.8 | 93284-93284 |
| courgette-setup | xdelta3-max_diff_t1 | 1 | 1 | 0.073061 | 0.078125 | 20.1 | 56538-56538 |
| courgette-setup | bsdiff_diff_t1 | 1 | 1 | 0.199751 | 0.171875 | 27.4 | 30703-30703 |
| courgette-setup | weld_apply | 3 | auto | 0.015602 | 0.015625 | 7.3 | 6814-6814 |
| courgette-setup | weld-fast_apply | 3 | auto | 0.011978 | 0.015625 | 6.3 | 33608-33608 |
| courgette-setup | weld-max_apply | 3 | auto | 0.014923 | 0.046875 | 7.3 | 6263-6263 |
| courgette-setup | weld-mem_apply | 3 | auto | 0.016455 | 0.015625 | 7.3 | 6814-6814 |
| courgette-setup | hdiffz_apply | 3 | 1 | 0.011315 | 0.000000 | 6.5 | 31385-31385 |
| courgette-setup | hdiffz-fast_apply | 3 | 1 | 0.011968 | 0.000000 | 7.1 | 136061-136061 |
| courgette-setup | hdiffz-max_apply | 3 | 1 | 0.013513 | 0.000000 | 6.8 | 28204-28204 |
| courgette-setup | bidiff_apply | 3 | 1 | 0.016939 | 0.015625 | 9.2 | 40137-40137 |
| courgette-setup | bidiff-max_apply | 3 | 1 | 0.015140 | 0.015625 | 9.2 | 32429-32429 |
| courgette-setup | hdiffz_apply_t2 | 3 | 2 | 0.011949 | 0.000000 | 7.0 | 31385-31385 |
| courgette-setup | hdiffz_apply_t3 | 3 | 3 | 0.012912 | 0.015625 | 7.0 | 31385-31385 |
| courgette-setup | hdiffz_apply_t4 | 3 | 4 | 0.013485 | 0.000000 | 7.0 | 31385-31385 |
| courgette-setup | hdiffz_apply_t5 | 3 | 5 | 0.012307 | 0.015625 | 7.0 | 31385-31385 |
| courgette-setup | hdiffz-fast_apply_t2 | 3 | 2 | 0.012191 | 0.000000 | 7.8 | 136061-136061 |
| courgette-setup | hdiffz-fast_apply_t3 | 3 | 3 | 0.012745 | 0.015625 | 7.9 | 136061-136061 |
| courgette-setup | hdiffz-fast_apply_t4 | 3 | 4 | 0.013391 | 0.000000 | 7.9 | 136061-136061 |
| courgette-setup | hdiffz-fast_apply_t5 | 3 | 5 | 0.014235 | 0.015625 | 7.9 | 136061-136061 |
| courgette-setup | hdiffz-max_apply_t2 | 3 | 2 | 0.015412 | 0.000000 | 7.3 | 28204-28204 |
| courgette-setup | hdiffz-max_apply_t3 | 3 | 3 | 0.015966 | 0.015625 | 7.3 | 28204-28204 |
| courgette-setup | hdiffz-max_apply_t4 | 3 | 4 | 0.015594 | 0.015625 | 7.2 | 28204-28204 |
| courgette-setup | hdiffz-max_apply_t5 | 3 | 5 | 0.015197 | 0.015625 | 7.3 | 28204-28204 |
| courgette-setup | bidiff_apply_t20 | 3 | 20 | 0.018264 | 0.015625 | 10.0 | 40137-40137 |
| courgette-setup | bidiff-max_apply_t20 | 3 | 20 | 0.016691 | 0.015625 | 10.0 | 32429-32429 |
| courgette-setup | zstd_apply | 1 | 1 | 0.106799 | 0.000000 | 7.0 | 38279-38279 |
| courgette-setup | zstd-fast_apply | 1 | 1 | 0.105880 | 0.000000 | 7.0 | 46338-46338 |
| courgette-setup | zstd-max_apply | 1 | 1 | 0.107704 | 0.015625 | 7.0 | 38232-38232 |
| courgette-setup | xdelta3_apply | 1 | 1 | 0.017250 | 0.000000 | 6.7 | 56538-56538 |
| courgette-setup | xdelta3-fast_apply | 1 | 1 | 0.018138 | 0.015625 | 6.8 | 93284-93284 |
| courgette-setup | xdelta3-max_apply | 1 | 1 | 0.017614 | 0.015625 | 6.7 | 56538-56538 |
| courgette-setup | bsdiff_apply | 1 | 1 | 0.048837 | 0.046875 | 14.0 | 30703-30703 |
| courgette-chrome64 | weld_diff_t20 | 3 | 20 | 0.109632 | 0.343750 | 14.2 | 34168-34168 |
| courgette-chrome64 | weld-fast_diff_t20 | 3 | 20 | 0.021441 | 0.093750 | 10.0 | 85300-85300 |
| courgette-chrome64 | weld-max_diff_t20 | 3 | 20 | 0.269341 | 0.765625 | 29.1 | 32062-32062 |
| courgette-chrome64 | hdiffz_diff_t20 | 3 | 20 | 0.109735 | 0.093750 | 11.9 | 75701-75701 |
| courgette-chrome64 | hdiffz-fast_diff_t20 | 3 | 20 | 0.031847 | 0.015625 | 8.3 | 230504-230504 |
| courgette-chrome64 | hdiffz-max_diff_t20 | 3 | 20 | 0.106873 | 0.421875 | 11.5 | 68956-68956 |
| courgette-chrome64 | bidiff_diff_t20 | 3 | 20 | 0.034145 | 0.031250 | 13.3 | 105664-105664 |
| courgette-chrome64 | bidiff-max_diff_t20 | 3 | 20 | 0.245226 | 0.250000 | 29.2 | 87843-87843 |
| courgette-chrome64 | zstd_diff_t1 | 1 | 1 | 0.341908 | 0.328125 | 40.0 | 87803-87803 |
| courgette-chrome64 | zstd-fast_diff_t1 | 1 | 1 | 0.031906 | 0.031250 | 7.8 | 111018-111018 |
| courgette-chrome64 | zstd-max_diff_t1 | 1 | 1 | 0.498534 | 0.484375 | 40.0 | 87755-87755 |
| courgette-chrome64 | xdelta3_diff_t1 | 1 | 1 | 0.123382 | 0.093750 | 20.6 | 118949-118949 |
| courgette-chrome64 | xdelta3-fast_diff_t1 | 1 | 1 | 0.056444 | 0.062500 | 15.5 | 185162-185162 |
| courgette-chrome64 | xdelta3-max_diff_t1 | 1 | 1 | 0.131466 | 0.125000 | 20.6 | 118949-118949 |
| courgette-chrome64 | bsdiff_diff_t1 | 1 | 1 | 0.196416 | 0.187500 | 24.5 | 88838-88838 |
| courgette-chrome64 | weld_apply | 3 | auto | 0.015954 | 0.015625 | 7.4 | 34168-34168 |
| courgette-chrome64 | weld-fast_apply | 3 | auto | 0.012549 | 0.015625 | 6.3 | 85300-85300 |
| courgette-chrome64 | weld-max_apply | 3 | auto | 0.018201 | 0.015625 | 7.3 | 32062-32062 |
| courgette-chrome64 | weld-mem_apply | 3 | auto | 0.015757 | 0.015625 | 7.4 | 34168-34168 |
| courgette-chrome64 | hdiffz_apply | 3 | 1 | 0.013710 | 0.000000 | 6.4 | 75701-75701 |
| courgette-chrome64 | hdiffz-fast_apply | 3 | 1 | 0.013701 | 0.015625 | 7.0 | 230504-230504 |
| courgette-chrome64 | hdiffz-max_apply | 3 | 1 | 0.018689 | 0.015625 | 6.7 | 68956-68956 |
| courgette-chrome64 | bidiff_apply | 3 | 1 | 0.016547 | 0.015625 | 8.9 | 105664-105664 |
| courgette-chrome64 | bidiff-max_apply | 3 | 1 | 0.015888 | 0.000000 | 8.8 | 87843-87843 |
| courgette-chrome64 | hdiffz_apply_t2 | 3 | 2 | 0.013054 | 0.015625 | 7.0 | 75701-75701 |
| courgette-chrome64 | hdiffz_apply_t3 | 3 | 3 | 0.013091 | 0.000000 | 7.0 | 75701-75701 |
| courgette-chrome64 | hdiffz_apply_t4 | 3 | 4 | 0.013371 | 0.000000 | 7.0 | 75701-75701 |
| courgette-chrome64 | hdiffz_apply_t5 | 3 | 5 | 0.012854 | 0.015625 | 7.0 | 75701-75701 |
| courgette-chrome64 | hdiffz-fast_apply_t2 | 3 | 2 | 0.014803 | 0.000000 | 7.9 | 230504-230504 |
| courgette-chrome64 | hdiffz-fast_apply_t3 | 3 | 3 | 0.013533 | 0.015625 | 8.2 | 230504-230504 |
| courgette-chrome64 | hdiffz-fast_apply_t4 | 3 | 4 | 0.015087 | 0.015625 | 8.2 | 230504-230504 |
| courgette-chrome64 | hdiffz-fast_apply_t5 | 3 | 5 | 0.013781 | 0.000000 | 8.2 | 230504-230504 |
| courgette-chrome64 | hdiffz-max_apply_t2 | 3 | 2 | 0.017193 | 0.015625 | 7.2 | 68956-68956 |
| courgette-chrome64 | hdiffz-max_apply_t3 | 3 | 3 | 0.017524 | 0.015625 | 7.2 | 68956-68956 |
| courgette-chrome64 | hdiffz-max_apply_t4 | 3 | 4 | 0.017876 | 0.015625 | 7.2 | 68956-68956 |
| courgette-chrome64 | hdiffz-max_apply_t5 | 3 | 5 | 0.017796 | 0.015625 | 7.2 | 68956-68956 |
| courgette-chrome64 | bidiff_apply_t20 | 3 | 20 | 0.016459 | 0.015625 | 9.7 | 105664-105664 |
| courgette-chrome64 | bidiff-max_apply_t20 | 3 | 20 | 0.016521 | 0.015625 | 9.7 | 87843-87843 |
| courgette-chrome64 | zstd_apply | 1 | 1 | 0.098784 | 0.031250 | 6.7 | 87803-87803 |
| courgette-chrome64 | zstd-fast_apply | 1 | 1 | 0.094838 | 0.015625 | 6.7 | 111018-111018 |
| courgette-chrome64 | zstd-max_apply | 1 | 1 | 0.096002 | 0.015625 | 6.7 | 87755-87755 |
| courgette-chrome64 | xdelta3_apply | 1 | 1 | 0.021085 | 0.015625 | 6.8 | 118949-118949 |
| courgette-chrome64 | xdelta3-fast_apply | 1 | 1 | 0.026408 | 0.031250 | 7.1 | 185162-185162 |
| courgette-chrome64 | xdelta3-max_apply | 1 | 1 | 0.021176 | 0.015625 | 6.8 | 118949-118949 |
| courgette-chrome64 | bsdiff_apply | 1 | 1 | 0.052476 | 0.046875 | 13.8 | 88838-88838 |
| libxul-69.0-69.0.1 | weld_diff_t20 | 3 | 20 | 2.693789 | 30.562500 | 752.8 | 2817444-2817444 |
| libxul-69.0-69.0.1 | weld-fast_diff_t20 | 3 | 20 | 0.300739 | 3.750000 | 402.0 | 7923175-7923175 |
| libxul-69.0-69.0.1 | weld-max_diff_t20 | 3 | 20 | 8.096436 | 93.531250 | 781.6 | 2541722-2541722 |
| libxul-69.0-69.0.1 | hdiffz_diff_t20 | 3 | 20 | 11.266898 | 39.609375 | 588.8 | 6597032-6597032 |
| libxul-69.0-69.0.1 | hdiffz-fast_diff_t20 | 3 | 20 | 1.952791 | 5.375000 | 97.9 | 25357771-25357771 |
| libxul-69.0-69.0.1 | hdiffz-max_diff_t20 | 3 | 20 | 9.975893 | 40.234375 | 589.9 | 5878197-5878197 |
| libxul-69.0-69.0.1 | bidiff_diff_t20 | 3 | 20 | 0.465146 | 4.406250 | 318.3 | 10228090-10228090 |
| libxul-69.0-69.0.1 | bidiff-max_diff_t20 | 3 | 20 | 42.350001 | 46.062500 | 349.9 | 7749202-7749202 |
| libxul-69.0-69.0.1 | zstd_diff_t1 | 1 | 1 | 69.040281 | 68.656250 | 401.2 | 12691357-12691357 |
| libxul-69.0-69.0.1 | zstd-fast_diff_t1 | 1 | 1 | 0.670967 | 0.703125 | 256.2 | 30800860-30800860 |
| libxul-69.0-69.0.1 | zstd-max_diff_t1 | 1 | 1 | 183.470155 | 182.421875 | 967.3 | 10250974-10250974 |
| libxul-69.0-69.0.1 | xdelta3_diff_t1 | 1 | 1 | 23.131525 | 23.031250 | 412.4 | 14978765-14978765 |
| libxul-69.0-69.0.1 | xdelta3-fast_diff_t1 | 1 | 1 | 8.903447 | 8.859375 | 170.9 | 26078206-26078206 |
| libxul-69.0-69.0.1 | xdelta3-max_diff_t1 | 1 | 1 | 23.201524 | 23.125000 | 732.3 | 14863143-14863143 |
| libxul-69.0-69.0.1 | bsdiff_diff_t1 | 1 | 1 | 72.388952 | 72.156250 | 2166.6 | 7474060-7474060 |
| libxul-69.0-69.0.1 | weld_apply | 3 | auto | 0.126879 | 1.406250 | 340.5 | 2817444-2817444 |
| libxul-69.0-69.0.1 | weld-fast_apply | 3 | auto | 0.053415 | 0.500000 | 269.6 | 7923175-7923175 |
| libxul-69.0-69.0.1 | weld-max_apply | 3 | auto | 0.134729 | 1.609375 | 336.8 | 2541722-2541722 |
| libxul-69.0-69.0.1 | weld-mem_apply | 3 | auto | 0.248567 | 1.406250 | 194.5 | 2817444-2817444 |
| libxul-69.0-69.0.1 | hdiffz_apply | 3 | 1 | 0.301242 | 0.296875 | 21.0 | 6597032-6597032 |
| libxul-69.0-69.0.1 | hdiffz-fast_apply | 3 | 1 | 0.311415 | 0.312500 | 21.1 | 25357771-25357771 |
| libxul-69.0-69.0.1 | hdiffz-max_apply | 3 | 1 | 0.633675 | 0.625000 | 28.9 | 5878197-5878197 |
| libxul-69.0-69.0.1 | bidiff_apply | 3 | 1 | 0.276329 | 0.281250 | 256.7 | 10228090-10228090 |
| libxul-69.0-69.0.1 | bidiff-max_apply | 3 | 1 | 0.253682 | 0.250000 | 254.3 | 7749202-7749202 |
| libxul-69.0-69.0.1 | hdiffz_apply_t2 | 3 | 2 | 0.303671 | 0.343750 | 21.4 | 6597032-6597032 |
| libxul-69.0-69.0.1 | hdiffz_apply_t3 | 3 | 3 | 0.307186 | 0.406250 | 21.4 | 6597032-6597032 |
| libxul-69.0-69.0.1 | hdiffz_apply_t4 | 3 | 4 | 0.307854 | 0.343750 | 21.5 | 6597032-6597032 |
| libxul-69.0-69.0.1 | hdiffz_apply_t5 | 3 | 5 | 0.314371 | 0.406250 | 21.4 | 6597032-6597032 |
| libxul-69.0-69.0.1 | hdiffz-fast_apply_t2 | 3 | 2 | 0.316089 | 0.375000 | 21.5 | 25357771-25357771 |
| libxul-69.0-69.0.1 | hdiffz-fast_apply_t3 | 3 | 3 | 0.311385 | 0.390625 | 21.5 | 25357771-25357771 |
| libxul-69.0-69.0.1 | hdiffz-fast_apply_t4 | 3 | 4 | 0.318382 | 0.421875 | 21.6 | 25357771-25357771 |
| libxul-69.0-69.0.1 | hdiffz-fast_apply_t5 | 3 | 5 | 0.323615 | 0.390625 | 21.6 | 25357771-25357771 |
| libxul-69.0-69.0.1 | hdiffz-max_apply_t2 | 3 | 2 | 0.635807 | 0.687500 | 29.2 | 5878197-5878197 |
| libxul-69.0-69.0.1 | hdiffz-max_apply_t3 | 3 | 3 | 0.555757 | 0.718750 | 29.2 | 5878197-5878197 |
| libxul-69.0-69.0.1 | hdiffz-max_apply_t4 | 3 | 4 | 0.561517 | 0.734375 | 29.3 | 5878197-5878197 |
| libxul-69.0-69.0.1 | hdiffz-max_apply_t5 | 3 | 5 | 0.562322 | 0.765625 | 29.2 | 5878197-5878197 |
| libxul-69.0-69.0.1 | bidiff_apply_t20 | 3 | 20 | 0.079113 | 0.656250 | 271.2 | 10228090-10228090 |
| libxul-69.0-69.0.1 | bidiff-max_apply_t20 | 3 | 20 | 0.079974 | 0.609375 | 267.7 | 7749202-7749202 |
| libxul-69.0-69.0.1 | zstd_apply | 1 | 1 | 0.216110 | 0.312500 | 246.7 | 12691357-12691357 |
| libxul-69.0-69.0.1 | zstd-fast_apply | 1 | 1 | 0.245460 | 0.250000 | 246.8 | 30800860-30800860 |
| libxul-69.0-69.0.1 | zstd-max_apply | 1 | 1 | 0.217773 | 0.265625 | 246.7 | 10250974-10250974 |
| libxul-69.0-69.0.1 | xdelta3_apply | 1 | 1 | 1.260369 | 1.265625 | 91.0 | 14978765-14978765 |
| libxul-69.0-69.0.1 | xdelta3-fast_apply | 1 | 1 | 1.928991 | 1.921875 | 92.3 | 26078206-26078206 |
| libxul-69.0-69.0.1 | xdelta3-max_apply | 1 | 1 | 1.230242 | 1.218750 | 155.8 | 14863143-14863143 |
| libxul-69.0-69.0.1 | bsdiff_apply | 1 | 1 | 1.224183 | 1.093750 | 377.3 | 7474060-7474060 |
| curl-7.85.0-7.86.0 | weld_diff_t20 | 3 | 20 | 0.310206 | 1.281250 | 90.8 | 237412-237412 |
| curl-7.85.0-7.86.0 | weld-fast_diff_t20 | 3 | 20 | 0.055948 | 0.203125 | 70.6 | 271046-271046 |
| curl-7.85.0-7.86.0 | weld-max_diff_t20 | 3 | 20 | 0.682808 | 7.984375 | 174.5 | 205432-205432 |
| curl-7.85.0-7.86.0 | hdiffz_diff_t20 | 3 | 20 | 0.598943 | 1.296875 | 34.3 | 249963-249963 |
| curl-7.85.0-7.86.0 | hdiffz-fast_diff_t20 | 3 | 20 | 0.160411 | 0.328125 | 21.3 | 318675-318675 |
| curl-7.85.0-7.86.0 | hdiffz-max_diff_t20 | 3 | 20 | 0.545935 | 1.593750 | 34.9 | 222856-222856 |
| curl-7.85.0-7.86.0 | bidiff_diff_t20 | 3 | 20 | 0.063543 | 0.453125 | 78.7 | 402245-402245 |
| curl-7.85.0-7.86.0 | bidiff-max_diff_t20 | 3 | 20 | 2.022171 | 2.328125 | 94.5 | 354171-354171 |
| curl-7.85.0-7.86.0 | zstd_diff_t1 | 1 | 1 | 10.792013 | 10.750000 | 152.6 | 259050-259050 |
| curl-7.85.0-7.86.0 | zstd-fast_diff_t1 | 1 | 1 | 0.094162 | 0.062500 | 58.5 | 452820-452820 |
| curl-7.85.0-7.86.0 | zstd-max_diff_t1 | 1 | 1 | 15.811963 | 15.765625 | 712.5 | 240365-240365 |
| curl-7.85.0-7.86.0 | xdelta3_diff_t1 | 1 | 1 | 0.531410 | 0.531250 | 244.4 | 315170-315170 |
| curl-7.85.0-7.86.0 | xdelta3-fast_diff_t1 | 1 | 1 | 0.229792 | 0.218750 | 123.5 | 535692-535692 |
| curl-7.85.0-7.86.0 | xdelta3-max_diff_t1 | 1 | 1 | 0.535216 | 0.546875 | 244.4 | 315170-315170 |
| curl-7.85.0-7.86.0 | bsdiff_diff_t1 | 1 | 1 | 9.325415 | 9.250000 | 457.9 | 282430-282430 |
| curl-7.85.0-7.86.0 | weld_apply | 3 | auto | 0.021144 | 0.031250 | 56.2 | 237412-237412 |
| curl-7.85.0-7.86.0 | weld-fast_apply | 3 | auto | 0.022024 | 0.296875 | 56.2 | 271046-271046 |
| curl-7.85.0-7.86.0 | weld-max_apply | 3 | auto | 0.030915 | 0.203125 | 56.1 | 205432-205432 |
| curl-7.85.0-7.86.0 | weld-mem_apply | 3 | auto | 0.052099 | 0.046875 | 10.7 | 237412-237412 |
| curl-7.85.0-7.86.0 | hdiffz_apply | 3 | 1 | 0.042260 | 0.046875 | 13.5 | 249963-249963 |
| curl-7.85.0-7.86.0 | hdiffz-fast_apply | 3 | 1 | 0.039588 | 0.031250 | 13.6 | 318675-318675 |
| curl-7.85.0-7.86.0 | hdiffz-max_apply | 3 | 1 | 0.055735 | 0.046875 | 13.6 | 222856-222856 |
| curl-7.85.0-7.86.0 | bidiff_apply | 3 | 1 | 0.055842 | 0.046875 | 57.7 | 402245-402245 |
| curl-7.85.0-7.86.0 | bidiff-max_apply | 3 | 1 | 0.054157 | 0.062500 | 57.7 | 354171-354171 |
| curl-7.85.0-7.86.0 | hdiffz_apply_t2 | 3 | 2 | 0.040980 | 0.046875 | 13.9 | 249963-249963 |
| curl-7.85.0-7.86.0 | hdiffz_apply_t3 | 3 | 3 | 0.042097 | 0.046875 | 13.9 | 249963-249963 |
| curl-7.85.0-7.86.0 | hdiffz_apply_t4 | 3 | 4 | 0.041122 | 0.031250 | 13.9 | 249963-249963 |
| curl-7.85.0-7.86.0 | hdiffz_apply_t5 | 3 | 5 | 0.041317 | 0.046875 | 13.9 | 249963-249963 |
| curl-7.85.0-7.86.0 | hdiffz-fast_apply_t2 | 3 | 2 | 0.043034 | 0.046875 | 14.0 | 318675-318675 |
| curl-7.85.0-7.86.0 | hdiffz-fast_apply_t3 | 3 | 3 | 0.042479 | 0.046875 | 14.1 | 318675-318675 |
| curl-7.85.0-7.86.0 | hdiffz-fast_apply_t4 | 3 | 4 | 0.046777 | 0.046875 | 14.1 | 318675-318675 |
| curl-7.85.0-7.86.0 | hdiffz-fast_apply_t5 | 3 | 5 | 0.043113 | 0.046875 | 14.1 | 318675-318675 |
| curl-7.85.0-7.86.0 | hdiffz-max_apply_t2 | 3 | 2 | 0.058045 | 0.078125 | 14.0 | 222856-222856 |
| curl-7.85.0-7.86.0 | hdiffz-max_apply_t3 | 3 | 3 | 0.056164 | 0.046875 | 14.0 | 222856-222856 |
| curl-7.85.0-7.86.0 | hdiffz-max_apply_t4 | 3 | 4 | 0.056345 | 0.078125 | 14.0 | 222856-222856 |
| curl-7.85.0-7.86.0 | hdiffz-max_apply_t5 | 3 | 5 | 0.057745 | 0.046875 | 14.0 | 222856-222856 |
| curl-7.85.0-7.86.0 | bidiff_apply_t20 | 3 | 20 | 0.031878 | 0.250000 | 68.1 | 402245-402245 |
| curl-7.85.0-7.86.0 | bidiff-max_apply_t20 | 3 | 20 | 0.032501 | 0.250000 | 70.2 | 354171-354171 |
| curl-7.85.0-7.86.0 | zstd_apply | 1 | 1 | 0.050895 | 0.046875 | 55.2 | 259050-259050 |
| curl-7.85.0-7.86.0 | zstd-fast_apply | 1 | 1 | 0.051476 | 0.031250 | 56.5 | 452820-452820 |
| curl-7.85.0-7.86.0 | zstd-max_apply | 1 | 1 | 0.052943 | 0.031250 | 55.2 | 240365-240365 |
| curl-7.85.0-7.86.0 | xdelta3_apply | 1 | 1 | 0.082434 | 0.078125 | 45.7 | 315170-315170 |
| curl-7.85.0-7.86.0 | xdelta3-fast_apply | 1 | 1 | 0.097698 | 0.093750 | 46.3 | 535692-535692 |
| curl-7.85.0-7.86.0 | xdelta3-max_apply | 1 | 1 | 0.082062 | 0.078125 | 45.7 | 315170-315170 |
| curl-7.85.0-7.86.0 | bsdiff_apply | 1 | 1 | 0.227687 | 0.171875 | 89.9 | 282430-282430 |
| postgresql-14.6-15.1 | weld_diff_t20 | 3 | 20 | 2.002594 | 16.343750 | 695.8 | 1947118-1947118 |
| postgresql-14.6-15.1 | weld-fast_diff_t20 | 3 | 20 | 0.197983 | 2.375000 | 338.9 | 2513986-2513986 |
| postgresql-14.6-15.1 | weld-max_diff_t20 | 3 | 20 | 3.787255 | 39.109375 | 955.9 | 1815835-1815835 |
| postgresql-14.6-15.1 | hdiffz_diff_t20 | 3 | 20 | 4.993206 | 11.562500 | 261.5 | 2108860-2108860 |
| postgresql-14.6-15.1 | hdiffz-fast_diff_t20 | 3 | 20 | 2.315878 | 5.328125 | 57.9 | 3211460-3211460 |
| postgresql-14.6-15.1 | hdiffz-max_diff_t20 | 3 | 20 | 4.120221 | 11.718750 | 263.2 | 1997928-1997928 |
| postgresql-14.6-15.1 | bidiff_diff_t20 | 3 | 20 | 0.299592 | 2.531250 | 428.9 | 3896913-3896913 |
| postgresql-14.6-15.1 | bidiff-max_diff_t20 | 3 | 20 | 19.224977 | 21.453125 | 460.8 | 3374417-3374417 |
| postgresql-14.6-15.1 | zstd_diff_t1 | 1 | 1 | 57.415421 | 57.250000 | 503.4 | 2244925-2244925 |
| postgresql-14.6-15.1 | zstd-fast_diff_t1 | 1 | 1 | 0.450592 | 0.453125 | 309.0 | 4287450-4287450 |
| postgresql-14.6-15.1 | zstd-max_diff_t1 | 1 | 1 | 150.347955 | 149.968750 | 1065.2 | 1937093-1937093 |
| postgresql-14.6-15.1 | xdelta3_diff_t1 | 1 | 1 | 6.968966 | 6.921875 | 407.9 | 3031352-3031352 |
| postgresql-14.6-15.1 | xdelta3-fast_diff_t1 | 1 | 1 | 2.138159 | 2.125000 | 167.5 | 6143538-6143538 |
| postgresql-14.6-15.1 | xdelta3-max_diff_t1 | 1 | 1 | 7.442174 | 7.406250 | 1367.9 | 3016795-3016795 |
| postgresql-14.6-15.1 | bsdiff_diff_t1 | 1 | 1 | 66.876031 | 66.703125 | 2549.5 | 2899422-2899422 |
| postgresql-14.6-15.1 | weld_apply | 3 | auto | 0.055155 | 0.625000 | 301.5 | 1947118-1947118 |
| postgresql-14.6-15.1 | weld-fast_apply | 3 | auto | 0.058109 | 0.484375 | 303.1 | 2513986-2513986 |
| postgresql-14.6-15.1 | weld-max_apply | 3 | auto | 0.096043 | 0.640625 | 301.1 | 1815835-1815835 |
| postgresql-14.6-15.1 | weld-mem_apply | 3 | auto | 0.271607 | 0.343750 | 27.4 | 1947118-1947118 |
| postgresql-14.6-15.1 | hdiffz_apply | 3 | 1 | 0.256691 | 0.250000 | 20.9 | 2108860-2108860 |
| postgresql-14.6-15.1 | hdiffz-fast_apply | 3 | 1 | 0.238427 | 0.234375 | 21.0 | 3211460-3211460 |
| postgresql-14.6-15.1 | hdiffz-max_apply | 3 | 1 | 0.367540 | 0.359375 | 21.1 | 1997928-1997928 |
| postgresql-14.6-15.1 | bidiff_apply | 3 | 1 | 0.244592 | 0.250000 | 297.6 | 3896913-3896913 |
| postgresql-14.6-15.1 | bidiff-max_apply | 3 | 1 | 0.239831 | 0.234375 | 297.1 | 3374417-3374417 |
| postgresql-14.6-15.1 | hdiffz_apply_t2 | 3 | 2 | 0.264177 | 0.359375 | 21.4 | 2108860-2108860 |
| postgresql-14.6-15.1 | hdiffz_apply_t3 | 3 | 3 | 0.273518 | 0.312500 | 21.4 | 2108860-2108860 |
| postgresql-14.6-15.1 | hdiffz_apply_t4 | 3 | 4 | 0.274045 | 0.312500 | 21.4 | 2108860-2108860 |
| postgresql-14.6-15.1 | hdiffz_apply_t5 | 3 | 5 | 0.275913 | 0.312500 | 21.4 | 2108860-2108860 |
| postgresql-14.6-15.1 | hdiffz-fast_apply_t2 | 3 | 2 | 0.253723 | 0.296875 | 21.4 | 3211460-3211460 |
| postgresql-14.6-15.1 | hdiffz-fast_apply_t3 | 3 | 3 | 0.264669 | 0.343750 | 21.5 | 3211460-3211460 |
| postgresql-14.6-15.1 | hdiffz-fast_apply_t4 | 3 | 4 | 0.258720 | 0.328125 | 21.5 | 3211460-3211460 |
| postgresql-14.6-15.1 | hdiffz-fast_apply_t5 | 3 | 5 | 0.258607 | 0.343750 | 21.4 | 3211460-3211460 |
| postgresql-14.6-15.1 | hdiffz-max_apply_t2 | 3 | 2 | 0.375651 | 0.359375 | 21.5 | 1997928-1997928 |
| postgresql-14.6-15.1 | hdiffz-max_apply_t3 | 3 | 3 | 0.362014 | 0.453125 | 21.5 | 1997928-1997928 |
| postgresql-14.6-15.1 | hdiffz-max_apply_t4 | 3 | 4 | 0.360885 | 0.468750 | 21.5 | 1997928-1997928 |
| postgresql-14.6-15.1 | hdiffz-max_apply_t5 | 3 | 5 | 0.358791 | 0.453125 | 21.5 | 1997928-1997928 |
| postgresql-14.6-15.1 | bidiff_apply_t20 | 3 | 20 | 0.077627 | 0.656250 | 313.6 | 3896913-3896913 |
| postgresql-14.6-15.1 | bidiff-max_apply_t20 | 3 | 20 | 0.078459 | 0.906250 | 312.7 | 3374417-3374417 |
| postgresql-14.6-15.1 | zstd_apply | 1 | 1 | 0.183379 | 0.265625 | 292.9 | 2244925-2244925 |
| postgresql-14.6-15.1 | zstd-fast_apply | 1 | 1 | 0.184257 | 0.265625 | 292.9 | 4287450-4287450 |
| postgresql-14.6-15.1 | zstd-max_apply | 1 | 1 | 0.181138 | 0.203125 | 292.9 | 1937093-1937093 |
| postgresql-14.6-15.1 | xdelta3_apply | 1 | 1 | 0.501685 | 0.484375 | 80.9 | 3031352-3031352 |
| postgresql-14.6-15.1 | xdelta3-fast_apply | 1 | 1 | 0.712589 | 0.703125 | 84.6 | 6143538-6143538 |
| postgresql-14.6-15.1 | xdelta3-max_apply | 1 | 1 | 0.508598 | 0.500000 | 273.1 | 3016795-3016795 |
| postgresql-14.6-15.1 | bsdiff_apply | 1 | 1 | 1.083259 | 1.015625 | 452.8 | 2899422-2899422 |
| ffmpeg-4.4.3-5.1.2 | weld_diff_t20 | 3 | 20 | 1.421908 | 7.046875 | 431.5 | 1103663-1103663 |
| ffmpeg-4.4.3-5.1.2 | weld-fast_diff_t20 | 3 | 20 | 0.121638 | 1.156250 | 182.1 | 1422938-1422938 |
| ffmpeg-4.4.3-5.1.2 | weld-max_diff_t20 | 3 | 20 | 2.270328 | 18.812500 | 524.0 | 1034426-1034426 |
| ffmpeg-4.4.3-5.1.2 | hdiffz_diff_t20 | 3 | 20 | 2.882182 | 6.890625 | 135.8 | 1200369-1200369 |
| ffmpeg-4.4.3-5.1.2 | hdiffz-fast_diff_t20 | 3 | 20 | 0.703129 | 1.875000 | 36.0 | 1624768-1624768 |
| ffmpeg-4.4.3-5.1.2 | hdiffz-max_diff_t20 | 3 | 20 | 2.379821 | 7.187500 | 124.8 | 1150185-1150185 |
| ffmpeg-4.4.3-5.1.2 | bidiff_diff_t20 | 3 | 20 | 0.169598 | 1.546875 | 227.8 | 2068468-2068468 |
| ffmpeg-4.4.3-5.1.2 | bidiff-max_diff_t20 | 3 | 20 | 5.600924 | 6.890625 | 243.9 | 1835440-1835440 |
| ffmpeg-4.4.3-5.1.2 | zstd_diff_t1 | 1 | 1 | 32.233838 | 32.109375 | 302.1 | 1183574-1183574 |
| ffmpeg-4.4.3-5.1.2 | zstd-fast_diff_t1 | 1 | 1 | 0.266732 | 0.265625 | 164.5 | 2043669-2043669 |
| ffmpeg-4.4.3-5.1.2 | zstd-max_diff_t1 | 1 | 1 | 66.854619 | 66.765625 | 862.5 | 1091567-1091567 |
| ffmpeg-4.4.3-5.1.2 | xdelta3_diff_t1 | 1 | 1 | 2.762952 | 2.734375 | 406.9 | 1459892-1459892 |
| ffmpeg-4.4.3-5.1.2 | xdelta3-fast_diff_t1 | 1 | 1 | 1.013821 | 1.015625 | 166.4 | 2713304-2713304 |
| ffmpeg-4.4.3-5.1.2 | xdelta3-max_diff_t1 | 1 | 1 | 2.796920 | 2.796875 | 726.9 | 1464194-1464194 |
| ffmpeg-4.4.3-5.1.2 | bsdiff_diff_t1 | 1 | 1 | 30.936901 | 30.875000 | 1321.8 | 1824768-1824768 |
| ffmpeg-4.4.3-5.1.2 | weld_apply | 3 | auto | 0.036734 | 0.328125 | 161.5 | 1103663-1103663 |
| ffmpeg-4.4.3-5.1.2 | weld-fast_apply | 3 | auto | 0.036334 | 0.375000 | 161.8 | 1422938-1422938 |
| ffmpeg-4.4.3-5.1.2 | weld-max_apply | 3 | auto | 0.065253 | 0.671875 | 160.9 | 1034426-1034426 |
| ffmpeg-4.4.3-5.1.2 | weld-mem_apply | 3 | auto | 0.186416 | 0.187500 | 20.3 | 1103663-1103663 |
| ffmpeg-4.4.3-5.1.2 | hdiffz_apply | 3 | 1 | 0.162748 | 0.156250 | 18.5 | 1200369-1200369 |
| ffmpeg-4.4.3-5.1.2 | hdiffz-fast_apply | 3 | 1 | 0.131856 | 0.125000 | 19.8 | 1624768-1624768 |
| ffmpeg-4.4.3-5.1.2 | hdiffz-max_apply | 3 | 1 | 0.228015 | 0.218750 | 18.5 | 1150185-1150185 |
| ffmpeg-4.4.3-5.1.2 | bidiff_apply | 3 | 1 | 0.136974 | 0.125000 | 160.6 | 2068468-2068468 |
| ffmpeg-4.4.3-5.1.2 | bidiff-max_apply | 3 | 1 | 0.134060 | 0.125000 | 160.4 | 1835440-1835440 |
| ffmpeg-4.4.3-5.1.2 | hdiffz_apply_t2 | 3 | 2 | 0.171228 | 0.218750 | 18.9 | 1200369-1200369 |
| ffmpeg-4.4.3-5.1.2 | hdiffz_apply_t3 | 3 | 3 | 0.175387 | 0.203125 | 18.9 | 1200369-1200369 |
| ffmpeg-4.4.3-5.1.2 | hdiffz_apply_t4 | 3 | 4 | 0.176215 | 0.187500 | 18.9 | 1200369-1200369 |
| ffmpeg-4.4.3-5.1.2 | hdiffz_apply_t5 | 3 | 5 | 0.175636 | 0.203125 | 18.9 | 1200369-1200369 |
| ffmpeg-4.4.3-5.1.2 | hdiffz-fast_apply_t2 | 3 | 2 | 0.141785 | 0.140625 | 20.2 | 1624768-1624768 |
| ffmpeg-4.4.3-5.1.2 | hdiffz-fast_apply_t3 | 3 | 3 | 0.148134 | 0.187500 | 20.2 | 1624768-1624768 |
| ffmpeg-4.4.3-5.1.2 | hdiffz-fast_apply_t4 | 3 | 4 | 0.146136 | 0.171875 | 20.2 | 1624768-1624768 |
| ffmpeg-4.4.3-5.1.2 | hdiffz-fast_apply_t5 | 3 | 5 | 0.147531 | 0.156250 | 20.2 | 1624768-1624768 |
| ffmpeg-4.4.3-5.1.2 | hdiffz-max_apply_t2 | 3 | 2 | 0.232422 | 0.218750 | 18.9 | 1150185-1150185 |
| ffmpeg-4.4.3-5.1.2 | hdiffz-max_apply_t3 | 3 | 3 | 0.217068 | 0.312500 | 18.9 | 1150185-1150185 |
| ffmpeg-4.4.3-5.1.2 | hdiffz-max_apply_t4 | 3 | 4 | 0.220648 | 0.234375 | 18.9 | 1150185-1150185 |
| ffmpeg-4.4.3-5.1.2 | hdiffz-max_apply_t5 | 3 | 5 | 0.218570 | 0.218750 | 18.9 | 1150185-1150185 |
| ffmpeg-4.4.3-5.1.2 | bidiff_apply_t20 | 3 | 20 | 0.053356 | 0.328125 | 174.3 | 2068468-2068468 |
| ffmpeg-4.4.3-5.1.2 | bidiff-max_apply_t20 | 3 | 20 | 0.051199 | 0.343750 | 170.5 | 1835440-1835440 |
| ffmpeg-4.4.3-5.1.2 | zstd_apply | 1 | 1 | 0.104591 | 0.156250 | 156.7 | 1183574-1183574 |
| ffmpeg-4.4.3-5.1.2 | zstd-fast_apply | 1 | 1 | 0.109944 | 0.125000 | 156.7 | 2043669-2043669 |
| ffmpeg-4.4.3-5.1.2 | zstd-max_apply | 1 | 1 | 0.108493 | 0.156250 | 156.5 | 1091567-1091567 |
| ffmpeg-4.4.3-5.1.2 | xdelta3_apply | 1 | 1 | 0.258840 | 0.250000 | 79.2 | 1459892-1459892 |
| ffmpeg-4.4.3-5.1.2 | xdelta3-fast_apply | 1 | 1 | 0.348625 | 0.343750 | 80.7 | 2713304-2713304 |
| ffmpeg-4.4.3-5.1.2 | xdelta3-max_apply | 1 | 1 | 0.264854 | 0.250000 | 143.2 | 1464194-1464194 |
| ffmpeg-4.4.3-5.1.2 | bsdiff_apply | 1 | 1 | 0.629410 | 0.578125 | 245.8 | 1824768-1824768 |
| go-1.19.2-1.19.3 | weld_diff_t20 | 3 | 20 | 5.514251 | 69.000000 | 2355.3 | 31369070-31369070 |
| go-1.19.2-1.19.3 | weld-fast_diff_t20 | 3 | 20 | 0.418041 | 5.515625 | 1058.9 | 33810189-33810189 |
| go-1.19.2-1.19.3 | weld-max_diff_t20 | 3 | 20 | 13.930351 | 151.828125 | 2196.4 | 31246977-31246977 |
| go-1.19.2-1.19.3 | hdiffz_diff_t20 | 3 | 20 | 15.934041 | 61.453125 | 444.3 | 32481070-32481070 |
| go-1.19.2-1.19.3 | hdiffz-fast_diff_t20 | 3 | 20 | 2.103354 | 10.125000 | 123.3 | 43945679-43945679 |
| go-1.19.2-1.19.3 | hdiffz-max_diff_t20 | 3 | 20 | 12.813941 | 59.062500 | 443.9 | 32275522-32275522 |
| go-1.19.2-1.19.3 | bidiff_diff_t20 | 3 | 20 | 0.876691 | 8.328125 | 1165.4 | 34900946-34900946 |
| go-1.19.2-1.19.3 | bidiff-max_diff_t20 | 3 | 20 | 36.604824 | 44.218750 | 1197.4 | 33515926-33515926 |
| go-1.19.2-1.19.3 | zstd_diff_t1 | 1 | 1 | 77.612478 | 77.484375 | 1259.7 | 39325116-39325116 |
| go-1.19.2-1.19.3 | zstd-fast_diff_t1 | 1 | 1 | 1.187459 | 1.281250 | 937.6 | 48326296-48326296 |
| go-1.19.2-1.19.3 | zstd-max_diff_t1 | 1 | 1 | 222.854851 | 222.265625 | 1834.2 | 34662218-34662218 |
| go-1.19.2-1.19.3 | xdelta3_diff_t1 | 1 | 1 | 21.896121 | 21.843750 | 415.9 | 39218690-39218690 |
| go-1.19.2-1.19.3 | xdelta3-fast_diff_t1 | 1 | 1 | 14.319952 | 14.218750 | 174.4 | 45988603-45988603 |
| go-1.19.2-1.19.3 | xdelta3-max_diff_t1 | 1 | 1 | 22.439559 | 22.390625 | 2655.7 | 38287234-38287234 |
| go-1.19.2-1.19.3 | bsdiff_diff_t1 | 1 | 1 | 326.018393 | 324.796875 | 8058.3 | 32719278-32719278 |
| go-1.19.2-1.19.3 | weld_apply | 3 | auto | 0.204854 | 2.656250 | 978.1 | 31369070-31369070 |
| go-1.19.2-1.19.3 | weld-fast_apply | 3 | auto | 0.148441 | 1.843750 | 969.2 | 33810189-33810189 |
| go-1.19.2-1.19.3 | weld-max_apply | 3 | auto | 0.687425 | 3.078125 | 978.0 | 31246977-31246977 |
| go-1.19.2-1.19.3 | weld-mem_apply | 3 | auto | 0.616675 | 2.000000 | 513.4 | 31369070-31369070 |
| go-1.19.2-1.19.3 | hdiffz_apply | 3 | 1 | 0.404436 | 0.390625 | 21.1 | 32481070-32481070 |
| go-1.19.2-1.19.3 | hdiffz-fast_apply | 3 | 1 | 0.426543 | 0.421875 | 21.1 | 43945679-43945679 |
| go-1.19.2-1.19.3 | hdiffz-max_apply | 3 | 1 | 1.179972 | 1.171875 | 28.9 | 32275522-32275522 |
| go-1.19.2-1.19.3 | bidiff_apply | 3 | 1 | 0.732871 | 0.734375 | 935.1 | 34900946-34900946 |
| go-1.19.2-1.19.3 | bidiff-max_apply | 3 | 1 | 0.707138 | 0.687500 | 933.8 | 33515926-33515926 |
| go-1.19.2-1.19.3 | hdiffz_apply_t2 | 3 | 2 | 0.424143 | 0.593750 | 21.5 | 32481070-32481070 |
| go-1.19.2-1.19.3 | hdiffz_apply_t3 | 3 | 3 | 0.436543 | 0.562500 | 21.5 | 32481070-32481070 |
| go-1.19.2-1.19.3 | hdiffz_apply_t4 | 3 | 4 | 0.456816 | 0.578125 | 21.6 | 32481070-32481070 |
| go-1.19.2-1.19.3 | hdiffz_apply_t5 | 3 | 5 | 0.454761 | 0.625000 | 21.6 | 32481070-32481070 |
| go-1.19.2-1.19.3 | hdiffz-fast_apply_t2 | 3 | 2 | 0.462057 | 0.625000 | 21.5 | 43945679-43945679 |
| go-1.19.2-1.19.3 | hdiffz-fast_apply_t3 | 3 | 3 | 0.488744 | 0.671875 | 21.6 | 43945679-43945679 |
| go-1.19.2-1.19.3 | hdiffz-fast_apply_t4 | 3 | 4 | 0.491091 | 0.718750 | 21.6 | 43945679-43945679 |
| go-1.19.2-1.19.3 | hdiffz-fast_apply_t5 | 3 | 5 | 0.492265 | 0.718750 | 21.6 | 43945679-43945679 |
| go-1.19.2-1.19.3 | hdiffz-max_apply_t2 | 3 | 2 | 1.208385 | 1.328125 | 29.3 | 32275522-32275522 |
| go-1.19.2-1.19.3 | hdiffz-max_apply_t3 | 3 | 3 | 1.174900 | 1.343750 | 29.3 | 32275522-32275522 |
| go-1.19.2-1.19.3 | hdiffz-max_apply_t4 | 3 | 4 | 1.200957 | 1.453125 | 29.3 | 32275522-32275522 |
| go-1.19.2-1.19.3 | hdiffz-max_apply_t5 | 3 | 5 | 1.191325 | 1.359375 | 29.3 | 32275522-32275522 |
| go-1.19.2-1.19.3 | bidiff_apply_t20 | 3 | 20 | 0.221771 | 2.265625 | 953.4 | 34900946-34900946 |
| go-1.19.2-1.19.3 | bidiff-max_apply_t20 | 3 | 20 | 0.224183 | 2.265625 | 951.3 | 33515926-33515926 |
| go-1.19.2-1.19.3 | zstd_apply | 1 | 1 | 0.562731 | 0.781250 | 901.6 | 39325116-39325116 |
| go-1.19.2-1.19.3 | zstd-fast_apply | 1 | 1 | 0.565710 | 0.859375 | 901.8 | 48326296-48326296 |
| go-1.19.2-1.19.3 | zstd-max_apply | 1 | 1 | 0.784687 | 0.796875 | 901.7 | 34662218-34662218 |
| go-1.19.2-1.19.3 | xdelta3_apply | 1 | 1 | 1.622537 | 1.609375 | 94.7 | 39218690-39218690 |
| go-1.19.2-1.19.3 | xdelta3-fast_apply | 1 | 1 | 2.031451 | 2.031250 | 94.5 | 45988603-45988603 |
| go-1.19.2-1.19.3 | xdelta3-max_apply | 1 | 1 | 1.611891 | 1.609375 | 541.9 | 38287234-38287234 |
| go-1.19.2-1.19.3 | bsdiff_apply | 1 | 1 | 3.887874 | 3.687500 | 1353.0 | 32719278-32719278 |
| vscode-1.69.2-1.73.1 | weld_diff_t20 | 3 | 20 | 14.967463 | 192.375000 | 3285.7 | 31144393-31144393 |
| vscode-1.69.2-1.73.1 | weld-fast_diff_t20 | 3 | 20 | 0.728202 | 9.906250 | 992.1 | 49581392-49581392 |
| vscode-1.69.2-1.73.1 | weld-max_diff_t20 | 3 | 20 | 47.595785 | 624.421875 | 3571.0 | 29053654-29053654 |
| vscode-1.69.2-1.73.1 | hdiffz_diff_t20 | 3 | 20 | 35.633291 | 165.734375 | 1273.8 | 42623563-42623563 |
| vscode-1.69.2-1.73.1 | hdiffz-fast_diff_t20 | 3 | 20 | 3.766090 | 16.046875 | 235.1 | 78628665-78628665 |
| vscode-1.69.2-1.73.1 | hdiffz-max_diff_t20 | 3 | 20 | 38.546597 | 163.531250 | 1267.9 | 39423077-39423077 |
| vscode-1.69.2-1.73.1 | bidiff_diff_t20 | 3 | 20 | 1.545256 | 15.031250 | 944.1 | 58832549-58832549 |
| vscode-1.69.2-1.73.1 | bidiff-max_diff_t20 | 3 | 20 | 61.443471 | 73.703125 | 975.9 | 50617019-50617028 |
| vscode-1.69.2-1.73.1 | zstd_diff_t1 | 1 | 1 | 139.441025 | 139.218750 | 1037.7 | 54184631-54184631 |
| vscode-1.69.2-1.73.1 | zstd-fast_diff_t1 | 1 | 1 | 1.669152 | 1.828125 | 712.8 | 82643722-82643722 |
| vscode-1.69.2-1.73.1 | zstd-max_diff_t1 | 1 | 1 | 325.679087 | 324.812500 | 1629.8 | 47815374-47815374 |
| vscode-1.69.2-1.73.1 | xdelta3_diff_t1 | 1 | 1 | 65.816009 | 65.687500 | 414.0 | 61691428-61691428 |
| vscode-1.69.2-1.73.1 | xdelta3-fast_diff_t1 | 1 | 1 | 26.879486 | 26.812500 | 172.7 | 83258080-83258080 |
| vscode-1.69.2-1.73.1 | xdelta3-max_diff_t1 | 1 | 1 | 70.283464 | 70.140625 | 2653.7 | 60966724-60966724 |
| vscode-1.69.2-1.73.1 | bsdiff_diff_t1 | 1 | 1 | 318.196972 | 317.390625 | 5865.9 | 52333322-52333322 |
| vscode-1.69.2-1.73.1 | weld_apply | 3 | auto | 1.149740 | 4.484375 | 555.3 | 31144393-31144393 |
| vscode-1.69.2-1.73.1 | weld-fast_apply | 3 | auto | 0.140745 | 1.546875 | 815.9 | 49581392-49581392 |
| vscode-1.69.2-1.73.1 | weld-max_apply | 3 | auto | 2.452828 | 5.937500 | 555.7 | 29053654-29053654 |
| vscode-1.69.2-1.73.1 | weld-mem_apply | 3 | auto | 1.148123 | 4.015625 | 560.2 | 31144393-31144393 |
| vscode-1.69.2-1.73.1 | hdiffz_apply | 3 | 1 | 1.413958 | 1.406250 | 21.1 | 42623563-42623563 |
| vscode-1.69.2-1.73.1 | hdiffz-fast_apply | 3 | 1 | 0.682495 | 0.687500 | 21.1 | 78628665-78628665 |
| vscode-1.69.2-1.73.1 | hdiffz-max_apply | 3 | 1 | 3.384515 | 3.359375 | 28.9 | 39423077-39423077 |
| vscode-1.69.2-1.73.1 | bidiff_apply | 3 | 1 | 0.770113 | 0.765625 | 735.2 | 58832549-58832549 |
| vscode-1.69.2-1.73.1 | bidiff-max_apply | 3 | 1 | 0.765467 | 0.765625 | 727.4 | 50617028-50617028 |
| vscode-1.69.2-1.73.1 | hdiffz_apply_t2 | 3 | 2 | 1.415747 | 1.515625 | 21.5 | 42623563-42623563 |
| vscode-1.69.2-1.73.1 | hdiffz_apply_t3 | 3 | 3 | 1.420053 | 1.656250 | 21.6 | 42623563-42623563 |
| vscode-1.69.2-1.73.1 | hdiffz_apply_t4 | 3 | 4 | 1.448948 | 1.703125 | 21.6 | 42623563-42623563 |
| vscode-1.69.2-1.73.1 | hdiffz_apply_t5 | 3 | 5 | 1.444548 | 1.687500 | 21.6 | 42623563-42623563 |
| vscode-1.69.2-1.73.1 | hdiffz-fast_apply_t2 | 3 | 2 | 0.707939 | 0.843750 | 21.5 | 78628665-78628665 |
| vscode-1.69.2-1.73.1 | hdiffz-fast_apply_t3 | 3 | 3 | 0.697822 | 0.859375 | 21.6 | 78628665-78628665 |
| vscode-1.69.2-1.73.1 | hdiffz-fast_apply_t4 | 3 | 4 | 0.736264 | 0.968750 | 21.6 | 78628665-78628665 |
| vscode-1.69.2-1.73.1 | hdiffz-fast_apply_t5 | 3 | 5 | 0.730683 | 0.921875 | 21.6 | 78628665-78628665 |
| vscode-1.69.2-1.73.1 | hdiffz-max_apply_t2 | 3 | 2 | 3.041652 | 3.515625 | 29.2 | 39423077-39423077 |
| vscode-1.69.2-1.73.1 | hdiffz-max_apply_t3 | 3 | 3 | 3.091250 | 3.859375 | 29.3 | 39423077-39423077 |
| vscode-1.69.2-1.73.1 | hdiffz-max_apply_t4 | 3 | 4 | 3.125284 | 3.734375 | 29.3 | 39423077-39423077 |
| vscode-1.69.2-1.73.1 | hdiffz-max_apply_t5 | 3 | 5 | 3.127972 | 3.765625 | 29.3 | 39423077-39423077 |
| vscode-1.69.2-1.73.1 | bidiff_apply_t20 | 3 | 20 | 0.185346 | 1.953125 | 752.5 | 58832549-58832549 |
| vscode-1.69.2-1.73.1 | bidiff-max_apply_t20 | 3 | 20 | 0.186242 | 1.671875 | 744.4 | 50617028-50617028 |
| vscode-1.69.2-1.73.1 | zstd_apply | 1 | 1 | 0.659443 | 0.953125 | 678.1 | 54184631-54184631 |
| vscode-1.69.2-1.73.1 | zstd-fast_apply | 1 | 1 | 0.597102 | 0.828125 | 678.1 | 82643722-82643722 |
| vscode-1.69.2-1.73.1 | zstd-max_apply | 1 | 1 | 0.662890 | 0.968750 | 678.1 | 47815374-47815374 |
| vscode-1.69.2-1.73.1 | xdelta3_apply | 1 | 1 | 4.542203 | 4.546875 | 96.2 | 61691428-61691428 |
| vscode-1.69.2-1.73.1 | xdelta3-fast_apply | 1 | 1 | 5.755496 | 5.718750 | 98.5 | 83258080-83258080 |
| vscode-1.69.2-1.73.1 | xdelta3-max_apply | 1 | 1 | 4.511372 | 4.531250 | 544.1 | 60966724-60966724 |
| vscode-1.69.2-1.73.1 | bsdiff_apply | 1 | 1 | 5.672239 | 5.546875 | 1075.8 | 52333322-52333322 |
| python-3.7.3-3.8.1 | weld_diff_t20 | 3 | 20 | 1.659348 | 10.515625 | 718.6 | 1804194-1804194 |
| python-3.7.3-3.8.1 | weld-fast_diff_t20 | 3 | 20 | 0.134709 | 1.218750 | 203.9 | 2979742-2979742 |
| python-3.7.3-3.8.1 | weld-max_diff_t20 | 3 | 20 | 3.482728 | 25.734375 | 736.9 | 1703725-1703725 |
| python-3.7.3-3.8.1 | hdiffz_diff_t20 | 3 | 20 | 3.179179 | 6.546875 | 133.1 | 2576133-2576133 |
| python-3.7.3-3.8.1 | hdiffz-fast_diff_t20 | 3 | 20 | 0.633542 | 1.890625 | 37.0 | 3250573-3250573 |
| python-3.7.3-3.8.1 | hdiffz-max_diff_t20 | 3 | 20 | 2.601570 | 7.312500 | 132.0 | 2488493-2488493 |
| python-3.7.3-3.8.1 | bidiff_diff_t20 | 3 | 20 | 0.227567 | 1.531250 | 240.9 | 3485108-3485108 |
| python-3.7.3-3.8.1 | bidiff-max_diff_t20 | 3 | 20 | 6.100507 | 7.593750 | 271.7 | 3098756-3098756 |
| python-3.7.3-3.8.1 | zstd_diff_t1 | 1 | 1 | 32.692264 | 32.609375 | 315.0 | 2513940-2513940 |
| python-3.7.3-3.8.1 | zstd-fast_diff_t1 | 1 | 1 | 0.236752 | 0.281250 | 177.9 | 3485279-3485279 |
| python-3.7.3-3.8.1 | zstd-max_diff_t1 | 1 | 1 | 76.185071 | 75.968750 | 876.0 | 2408477-2408477 |
| python-3.7.3-3.8.1 | xdelta3_diff_t1 | 1 | 1 | 3.956376 | 3.953125 | 409.5 | 3464339-3464339 |
| python-3.7.3-3.8.1 | xdelta3-fast_diff_t1 | 1 | 1 | 1.593995 | 1.562500 | 167.8 | 4695093-4695093 |
| python-3.7.3-3.8.1 | xdelta3-max_diff_t1 | 1 | 1 | 3.421991 | 3.406250 | 729.4 | 3001559-3001559 |
| python-3.7.3-3.8.1 | bsdiff_diff_t1 | 1 | 1 | 33.061816 | 32.937500 | 1429.9 | 3365818-3365818 |
| python-3.7.3-3.8.1 | weld_apply | 3 | auto | 0.197246 | 0.593750 | 118.9 | 1804194-1804194 |
| python-3.7.3-3.8.1 | weld-fast_apply | 3 | auto | 0.039864 | 0.328125 | 177.8 | 2979742-2979742 |
| python-3.7.3-3.8.1 | weld-max_apply | 3 | auto | 0.286306 | 0.593750 | 117.8 | 1703725-1703725 |
| python-3.7.3-3.8.1 | weld-mem_apply | 3 | auto | 0.199698 | 0.562500 | 118.2 | 1804194-1804194 |
| python-3.7.3-3.8.1 | hdiffz_apply | 3 | 1 | 0.144019 | 0.140625 | 20.5 | 2576133-2576133 |
| python-3.7.3-3.8.1 | hdiffz-fast_apply | 3 | 1 | 0.119977 | 0.109375 | 20.9 | 3250573-3250573 |
| python-3.7.3-3.8.1 | hdiffz-max_apply | 3 | 1 | 0.241454 | 0.234375 | 20.5 | 2488493-2488493 |
| python-3.7.3-3.8.1 | bidiff_apply | 3 | 1 | 0.143270 | 0.140625 | 173.2 | 3485108-3485108 |
| python-3.7.3-3.8.1 | bidiff-max_apply | 3 | 1 | 0.142586 | 0.140625 | 172.8 | 3098756-3098756 |
| python-3.7.3-3.8.1 | hdiffz_apply_t2 | 3 | 2 | 0.150390 | 0.156250 | 20.9 | 2576133-2576133 |
| python-3.7.3-3.8.1 | hdiffz_apply_t3 | 3 | 3 | 0.155499 | 0.171875 | 20.9 | 2576133-2576133 |
| python-3.7.3-3.8.1 | hdiffz_apply_t4 | 3 | 4 | 0.158953 | 0.171875 | 20.9 | 2576133-2576133 |
| python-3.7.3-3.8.1 | hdiffz_apply_t5 | 3 | 5 | 0.161619 | 0.203125 | 20.9 | 2576133-2576133 |
| python-3.7.3-3.8.1 | hdiffz-fast_apply_t2 | 3 | 2 | 0.129153 | 0.140625 | 21.4 | 3250573-3250573 |
| python-3.7.3-3.8.1 | hdiffz-fast_apply_t3 | 3 | 3 | 0.132672 | 0.140625 | 21.4 | 3250573-3250573 |
| python-3.7.3-3.8.1 | hdiffz-fast_apply_t4 | 3 | 4 | 0.136354 | 0.171875 | 21.4 | 3250573-3250573 |
| python-3.7.3-3.8.1 | hdiffz-fast_apply_t5 | 3 | 5 | 0.136817 | 0.171875 | 21.4 | 3250573-3250573 |
| python-3.7.3-3.8.1 | hdiffz-max_apply_t2 | 3 | 2 | 0.248873 | 0.265625 | 20.9 | 2488493-2488493 |
| python-3.7.3-3.8.1 | hdiffz-max_apply_t3 | 3 | 3 | 0.240325 | 0.312500 | 20.9 | 2488493-2488493 |
| python-3.7.3-3.8.1 | hdiffz-max_apply_t4 | 3 | 4 | 0.243229 | 0.281250 | 20.9 | 2488493-2488493 |
| python-3.7.3-3.8.1 | hdiffz-max_apply_t5 | 3 | 5 | 0.238666 | 0.312500 | 20.9 | 2488493-2488493 |
| python-3.7.3-3.8.1 | bidiff_apply_t20 | 3 | 20 | 0.054094 | 0.593750 | 183.7 | 3485108-3485108 |
| python-3.7.3-3.8.1 | bidiff-max_apply_t20 | 3 | 20 | 0.053743 | 0.343750 | 185.4 | 3098756-3098756 |
| python-3.7.3-3.8.1 | zstd_apply | 1 | 1 | 0.119596 | 0.140625 | 169.1 | 2513940-2513940 |
| python-3.7.3-3.8.1 | zstd-fast_apply | 1 | 1 | 0.116150 | 0.187500 | 169.0 | 3485279-3485279 |
| python-3.7.3-3.8.1 | zstd-max_apply | 1 | 1 | 0.116154 | 0.171875 | 169.0 | 2408477-2408477 |
| python-3.7.3-3.8.1 | xdelta3_apply | 1 | 1 | 0.363165 | 0.359375 | 82.6 | 3464339-3464339 |
| python-3.7.3-3.8.1 | xdelta3-fast_apply | 1 | 1 | 0.449198 | 0.437500 | 83.7 | 4695093-4695093 |
| python-3.7.3-3.8.1 | xdelta3-max_apply | 1 | 1 | 0.332116 | 0.328125 | 145.9 | 3001559-3001559 |
| python-3.7.3-3.8.1 | bsdiff_apply | 1 | 1 | 0.763783 | 0.750000 | 264.4 | 3365818-3365818 |
| micropython-esp8266 | weld_diff_t20 | 3 | 20 | 0.059313 | 0.093750 | 14.5 | 38261-38261 |
| micropython-esp8266 | weld-fast_diff_t20 | 3 | 20 | 0.020231 | 0.015625 | 9.3 | 42796-42796 |
| micropython-esp8266 | weld-max_diff_t20 | 3 | 20 | 0.092816 | 0.718750 | 28.0 | 35965-35965 |
| micropython-esp8266 | hdiffz_diff_t20 | 3 | 20 | 0.088536 | 0.343750 | 8.9 | 39678-39678 |
| micropython-esp8266 | hdiffz-fast_diff_t20 | 3 | 20 | 0.031175 | 0.015625 | 7.6 | 210684-210684 |
| micropython-esp8266 | hdiffz-max_diff_t20 | 3 | 20 | 0.084632 | 0.093750 | 9.5 | 37420-37420 |
| micropython-esp8266 | bidiff_diff_t20 | 3 | 20 | 0.030753 | 0.031250 | 12.7 | 62489-62489 |
| micropython-esp8266 | bidiff-max_diff_t20 | 3 | 20 | 0.303392 | 0.296875 | 28.6 | 50375-50375 |
| micropython-esp8266 | zstd_diff_t1 | 1 | 1 | 0.262978 | 0.234375 | 39.4 | 52367-52367 |
| micropython-esp8266 | zstd-fast_diff_t1 | 1 | 1 | 0.027634 | 0.015625 | 7.2 | 64211-64211 |
| micropython-esp8266 | zstd-max_diff_t1 | 1 | 1 | 0.449497 | 0.421875 | 39.5 | 52348-52348 |
| micropython-esp8266 | xdelta3_diff_t1 | 1 | 1 | 0.080798 | 0.046875 | 20.0 | 78017-78017 |
| micropython-esp8266 | xdelta3-fast_diff_t1 | 1 | 1 | 0.048455 | 0.046875 | 14.8 | 135625-135625 |
| micropython-esp8266 | xdelta3-max_diff_t1 | 1 | 1 | 0.075626 | 0.078125 | 20.1 | 78017-78017 |
| micropython-esp8266 | bsdiff_diff_t1 | 1 | 1 | 0.146125 | 0.140625 | 21.8 | 44605-44605 |
| micropython-esp8266 | weld_apply | 3 | auto | 0.011853 | 0.015625 | 5.7 | 38261-38261 |
| micropython-esp8266 | weld-fast_apply | 3 | auto | 0.012080 | 0.000000 | 5.6 | 42796-42796 |
| micropython-esp8266 | weld-max_apply | 3 | auto | 0.015162 | 0.015625 | 5.7 | 35965-35965 |
| micropython-esp8266 | weld-mem_apply | 3 | auto | 0.012766 | 0.000000 | 5.7 | 38261-38261 |
| micropython-esp8266 | hdiffz_apply | 3 | 1 | 0.013074 | 0.000000 | 5.8 | 39678-39678 |
| micropython-esp8266 | hdiffz-fast_apply | 3 | 1 | 0.012263 | 0.000000 | 6.4 | 210684-210684 |
| micropython-esp8266 | hdiffz-max_apply | 3 | 1 | 0.014862 | 0.000000 | 6.3 | 37420-37420 |
| micropython-esp8266 | bidiff_apply | 3 | 1 | 0.014792 | 0.000000 | 8.3 | 62489-62489 |
| micropython-esp8266 | bidiff-max_apply | 3 | 1 | 0.015691 | 0.015625 | 8.3 | 50375-50375 |
| micropython-esp8266 | hdiffz_apply_t2 | 3 | 2 | 0.011511 | 0.000000 | 6.3 | 39678-39678 |
| micropython-esp8266 | hdiffz_apply_t3 | 3 | 3 | 0.012279 | 0.000000 | 6.3 | 39678-39678 |
| micropython-esp8266 | hdiffz_apply_t4 | 3 | 4 | 0.012124 | 0.000000 | 6.3 | 39678-39678 |
| micropython-esp8266 | hdiffz_apply_t5 | 3 | 5 | 0.012285 | 0.000000 | 6.4 | 39678-39678 |
| micropython-esp8266 | hdiffz-fast_apply_t2 | 3 | 2 | 0.013746 | 0.000000 | 7.1 | 210684-210684 |
| micropython-esp8266 | hdiffz-fast_apply_t3 | 3 | 3 | 0.012433 | 0.015625 | 7.4 | 210684-210684 |
| micropython-esp8266 | hdiffz-fast_apply_t4 | 3 | 4 | 0.013230 | 0.015625 | 7.4 | 210684-210684 |
| micropython-esp8266 | hdiffz-fast_apply_t5 | 3 | 5 | 0.014402 | 0.015625 | 7.4 | 210684-210684 |
| micropython-esp8266 | hdiffz-max_apply_t2 | 3 | 2 | 0.015003 | 0.031250 | 6.6 | 37420-37420 |
| micropython-esp8266 | hdiffz-max_apply_t3 | 3 | 3 | 0.015363 | 0.015625 | 6.7 | 37420-37420 |
| micropython-esp8266 | hdiffz-max_apply_t4 | 3 | 4 | 0.015007 | 0.000000 | 6.6 | 37420-37420 |
| micropython-esp8266 | hdiffz-max_apply_t5 | 3 | 5 | 0.014950 | 0.015625 | 6.6 | 37420-37420 |
| micropython-esp8266 | bidiff_apply_t20 | 3 | 20 | 0.017593 | 0.015625 | 9.2 | 62489-62489 |
| micropython-esp8266 | bidiff-max_apply_t20 | 3 | 20 | 0.015550 | 0.015625 | 9.1 | 50375-50375 |
| micropython-esp8266 | zstd_apply | 1 | 1 | 0.029706 | 0.015625 | 6.4 | 52367-52367 |
| micropython-esp8266 | zstd-fast_apply | 1 | 1 | 0.025743 | 0.000000 | 6.4 | 64211-64211 |
| micropython-esp8266 | zstd-max_apply | 1 | 1 | 0.025180 | 0.015625 | 6.4 | 52348-52348 |
| micropython-esp8266 | xdelta3_apply | 1 | 1 | 0.017798 | 0.031250 | 6.4 | 78017-78017 |
| micropython-esp8266 | xdelta3-fast_apply | 1 | 1 | 0.020670 | 0.015625 | 6.7 | 135625-135625 |
| micropython-esp8266 | xdelta3-max_apply | 1 | 1 | 0.017254 | 0.000000 | 6.4 | 78017-78017 |
| micropython-esp8266 | bsdiff_apply | 1 | 1 | 0.045150 | 0.031250 | 13.1 | 44605-44605 |
| fenix-132-133 | weld_diff_t20 | 3 | 20 | 10.141186 | 105.265625 | 2409.3 | 8938262-8938262 |
| fenix-132-133 | weld-fast_diff_t20 | 3 | 20 | 0.269913 | 2.171875 | 497.7 | 80582979-80582979 |
| fenix-132-133 | weld-max_diff_t20 | 3 | 20 | 30.057083 | 352.203125 | 3104.8 | 7925849-7925849 |
| fenix-132-133 | hdiffz_diff_t20 | 3 | 20 | 13.528866 | 60.703125 | 495.4 | 79994341-79994341 |
| fenix-132-133 | hdiffz-fast_diff_t20 | 3 | 20 | 0.449444 | 2.312500 | 166.7 | 80696737-80696737 |
| fenix-132-133 | hdiffz-max_diff_t20 | 3 | 20 | 10.112420 | 50.921875 | 567.8 | 79845263-79845263 |
| fenix-132-133 | bidiff_diff_t20 | 3 | 20 | 0.464528 | 6.125000 | 281.3 | 80792370-80792370 |
| fenix-132-133 | bidiff-max_diff_t20 | 3 | 20 | 10.552334 | 16.046875 | 312.7 | 80216909-80216909 |
| fenix-132-133 | zstd_diff_t1 | 1 | 1 | 46.041575 | 45.953125 | 429.9 | 80090865-80090865 |
| fenix-132-133 | zstd-fast_diff_t1 | 1 | 1 | 0.353147 | 0.437500 | 221.2 | 80766462-80766462 |
| fenix-132-133 | zstd-max_diff_t1 | 1 | 1 | 70.846899 | 70.750000 | 989.6 | 79877456-79877456 |
| fenix-132-133 | xdelta3_diff_t1 | 1 | 1 | 27.154253 | 26.953125 | 422.1 | 80297232-80297232 |
| fenix-132-133 | xdelta3-fast_diff_t1 | 1 | 1 | 24.872346 | 24.781250 | 179.6 | 80255913-80255913 |
| fenix-132-133 | xdelta3-max_diff_t1 | 1 | 1 | 25.010253 | 24.984375 | 741.7 | 80308044-80308044 |
| fenix-132-133 | bsdiff_diff_t1 | 1 | 1 | 210.624274 | 210.000000 | 1821.7 | 80817889-80817889 |
| fenix-132-133 | weld_apply | 3 | auto | 1.169665 | 11.281250 | 690.6 | 8938262-8938262 |
| fenix-132-133 | weld-fast_apply | 3 | auto | 0.073558 | 0.484375 | 362.8 | 80582979-80582979 |
| fenix-132-133 | weld-max_apply | 3 | auto | 1.497153 | 12.031250 | 697.1 | 7925849-7925849 |
| fenix-132-133 | weld-mem_apply | 3 | auto | 1.184255 | 12.062500 | 692.2 | 8938262-8938262 |
| fenix-132-133 | hdiffz_apply | 3 | 1 | 0.122831 | 0.109375 | 21.1 | 79994341-79994341 |
| fenix-132-133 | hdiffz-fast_apply | 3 | 1 | 0.098304 | 0.093750 | 20.9 | 80696737-80696737 |
| fenix-132-133 | hdiffz-max_apply | 3 | 1 | 1.049279 | 1.031250 | 28.9 | 79845263-79845263 |
| fenix-132-133 | bidiff_apply | 3 | 1 | 0.210660 | 0.203125 | 286.7 | 80792370-80792370 |
| fenix-132-133 | bidiff-max_apply | 3 | 1 | 0.217100 | 0.218750 | 286.1 | 80216909-80216909 |
| fenix-132-133 | hdiffz_apply_t2 | 3 | 2 | 0.125794 | 0.156250 | 21.5 | 79994341-79994341 |
| fenix-132-133 | hdiffz_apply_t3 | 3 | 3 | 0.123118 | 0.171875 | 21.6 | 79994341-79994341 |
| fenix-132-133 | hdiffz_apply_t4 | 3 | 4 | 0.132771 | 0.203125 | 21.6 | 79994341-79994341 |
| fenix-132-133 | hdiffz_apply_t5 | 3 | 5 | 0.132333 | 0.171875 | 21.6 | 79994341-79994341 |
| fenix-132-133 | hdiffz-fast_apply_t2 | 3 | 2 | 0.102456 | 0.109375 | 21.4 | 80696737-80696737 |
| fenix-132-133 | hdiffz-fast_apply_t3 | 3 | 3 | 0.089945 | 0.171875 | 21.4 | 80696737-80696737 |
| fenix-132-133 | hdiffz-fast_apply_t4 | 3 | 4 | 0.105513 | 0.218750 | 21.4 | 80696737-80696737 |
| fenix-132-133 | hdiffz-fast_apply_t5 | 3 | 5 | 0.104555 | 0.171875 | 21.4 | 80696737-80696737 |
| fenix-132-133 | hdiffz-max_apply_t2 | 3 | 2 | 1.031394 | 1.062500 | 29.2 | 79845263-79845263 |
| fenix-132-133 | hdiffz-max_apply_t3 | 3 | 3 | 1.033435 | 1.093750 | 29.3 | 79845263-79845263 |
| fenix-132-133 | hdiffz-max_apply_t4 | 3 | 4 | 1.041757 | 1.140625 | 29.3 | 79845263-79845263 |
| fenix-132-133 | hdiffz-max_apply_t5 | 3 | 5 | 1.037222 | 1.156250 | 29.3 | 79845263-79845263 |
| fenix-132-133 | bidiff_apply_t20 | 3 | 20 | 0.079287 | 0.640625 | 301.5 | 80792370-80792370 |
| fenix-132-133 | bidiff-max_apply_t20 | 3 | 20 | 0.078389 | 0.640625 | 300.6 | 80216909-80216909 |
| fenix-132-133 | zstd_apply | 1 | 1 | 0.143782 | 0.156250 | 209.5 | 80090865-80090865 |
| fenix-132-133 | zstd-fast_apply | 1 | 1 | 0.136379 | 0.218750 | 209.5 | 80766462-80766462 |
| fenix-132-133 | zstd-max_apply | 1 | 1 | 0.141314 | 0.234375 | 209.5 | 79877456-79877456 |
| fenix-132-133 | xdelta3_apply | 1 | 1 | 0.698312 | 0.703125 | 102.5 | 80297232-80297232 |
| fenix-132-133 | xdelta3-fast_apply | 1 | 1 | 0.704704 | 0.703125 | 102.5 | 80255913-80255913 |
| fenix-132-133 | xdelta3-max_apply | 1 | 1 | 0.686593 | 0.671875 | 166.5 | 80308044-80308044 |
| fenix-132-133 | bsdiff_apply | 1 | 1 | 4.498866 | 4.468750 | 369.6 | 80817889-80817889 |
| debian-netinst-12.7-12.8 | weld_diff_t20 | 3 | 20 | 11.994568 | 128.953125 | 5654.5 | 159251135-159251135 |
| debian-netinst-12.7-12.8 | weld-fast_diff_t20 | 3 | 20 | 0.867537 | 8.890625 | 2080.7 | 289959182-289959182 |
| debian-netinst-12.7-12.8 | weld-max_diff_t20 | 3 | 20 | 18.138326 | 215.468750 | 5662.1 | 159076941-159076941 |
| debian-netinst-12.7-12.8 | hdiffz_diff_t20 | 3 | 20 | 24.830269 | 270.968750 | 1575.7 | 288436224-288436224 |
| debian-netinst-12.7-12.8 | hdiffz-fast_diff_t20 | 3 | 20 | 2.279403 | 22.078125 | 570.8 | 289980932-289980932 |
| debian-netinst-12.7-12.8 | hdiffz-max_diff_t20 | 3 | 20 | 22.764960 | 230.171875 | 1674.8 | 287415260-287415260 |
| debian-netinst-12.7-12.8 | bidiff_diff_t20 | 3 | 20 | 2.059198 | 26.046875 | 1789.6 | 292458983-292458983 |
| debian-netinst-12.7-12.8 | bidiff-max_diff_t20 | 3 | 20 | 29.334995 | 52.203125 | 1821.6 | 291300838-291300838 |
| debian-netinst-12.7-12.8 | zstd_diff_t1 | 1 | 1 | 109.346681 | 109.359375 | 1946.9 | 226903499-226903499 |
| debian-netinst-12.7-12.8 | zstd-fast_diff_t1 | 1 | 1 | 1.464682 | 1.734375 | 1337.4 | 227671276-227671276 |
| debian-netinst-12.7-12.8 | zstd-max_diff_t1 | 1 | 1 | 213.756441 | 213.484375 | 2637.2 | 226254903-226254903 |
| debian-netinst-12.7-12.8 | xdelta3_diff_t1 | 1 | 1 | 95.179757 | 94.906250 | 423.6 | 289217165-289217165 |
| debian-netinst-12.7-12.8 | xdelta3-fast_diff_t1 | 1 | 1 | 88.924513 | 88.375000 | 181.5 | 289514638-289514638 |
| debian-netinst-12.7-12.8 | xdelta3-max_diff_t1 | 1 | 1 | 94.456495 | 94.031250 | 5223.4 | 288997673-288997673 |
| debian-netinst-12.7-12.8 | bsdiff_diff_t1 | 1 | 1 | 1577.599011 | 1567.781250 | 11368.8 | 292861103-292861103 |
| debian-netinst-12.7-12.8 | weld_apply | 3 | auto | 2.646423 | 24.140625 | 1376.3 | 159251135-159251135 |
| debian-netinst-12.7-12.8 | weld-fast_apply | 3 | auto | 0.295768 | 2.640625 | 1774.9 | 289959182-289959182 |
| debian-netinst-12.7-12.8 | weld-max_apply | 3 | auto | 2.678937 | 24.343750 | 1375.2 | 159076941-159076941 |
| debian-netinst-12.7-12.8 | weld-mem_apply | 3 | auto | 2.523725 | 24.375000 | 1376.2 | 159251135-159251135 |
| debian-netinst-12.7-12.8 | hdiffz_apply | 3 | 1 | 0.526085 | 0.484375 | 20.6 | 288436224-288436224 |
| debian-netinst-12.7-12.8 | hdiffz-fast_apply | 3 | 1 | 0.449291 | 0.437500 | 20.9 | 289980932-289980932 |
| debian-netinst-12.7-12.8 | hdiffz-max_apply | 3 | 1 | 3.940820 | 3.906250 | 28.4 | 287415260-287415260 |
| debian-netinst-12.7-12.8 | bidiff_apply | 3 | 1 | 1.069900 | 1.062500 | 1548.5 | 292458983-292458983 |
| debian-netinst-12.7-12.8 | bidiff-max_apply | 3 | 1 | 1.090956 | 1.093750 | 1547.4 | 291300838-291300838 |
| debian-netinst-12.7-12.8 | hdiffz_apply_t2 | 3 | 2 | 0.511352 | 0.593750 | 21.2 | 288436224-288436224 |
| debian-netinst-12.7-12.8 | hdiffz_apply_t3 | 3 | 3 | 0.540001 | 0.718750 | 21.4 | 288436224-288436224 |
| debian-netinst-12.7-12.8 | hdiffz_apply_t4 | 3 | 4 | 0.613307 | 0.937500 | 21.5 | 288436224-288436224 |
| debian-netinst-12.7-12.8 | hdiffz_apply_t5 | 3 | 5 | 0.578000 | 0.906250 | 21.5 | 288436224-288436224 |
| debian-netinst-12.7-12.8 | hdiffz-fast_apply_t2 | 3 | 2 | 0.465877 | 0.531250 | 21.3 | 289980932-289980932 |
| debian-netinst-12.7-12.8 | hdiffz-fast_apply_t3 | 3 | 3 | 0.438018 | 0.734375 | 21.3 | 289980932-289980932 |
| debian-netinst-12.7-12.8 | hdiffz-fast_apply_t4 | 3 | 4 | 0.507528 | 0.937500 | 21.3 | 289980932-289980932 |
| debian-netinst-12.7-12.8 | hdiffz-fast_apply_t5 | 3 | 5 | 0.475867 | 0.875000 | 21.3 | 289980932-289980932 |
| debian-netinst-12.7-12.8 | hdiffz-max_apply_t2 | 3 | 2 | 3.915353 | 4.031250 | 29.0 | 287415260-287415260 |
| debian-netinst-12.7-12.8 | hdiffz-max_apply_t3 | 3 | 3 | 3.906614 | 4.093750 | 29.1 | 287415260-287415260 |
| debian-netinst-12.7-12.8 | hdiffz-max_apply_t4 | 3 | 4 | 3.976352 | 4.328125 | 29.2 | 287415260-287415260 |
| debian-netinst-12.7-12.8 | hdiffz-max_apply_t5 | 3 | 5 | 3.955094 | 4.375000 | 29.2 | 287415260-287415260 |
| debian-netinst-12.7-12.8 | bidiff_apply_t20 | 3 | 20 | 0.350483 | 3.250000 | 1565.4 | 292458983-292458983 |
| debian-netinst-12.7-12.8 | bidiff-max_apply_t20 | 3 | 20 | 0.343534 | 3.281250 | 1562.6 | 291300838-291300838 |
| debian-netinst-12.7-12.8 | zstd_apply | 1 | 1 | 0.849386 | 1.187500 | 1269.4 | 226903499-226903499 |
| debian-netinst-12.7-12.8 | zstd-fast_apply | 1 | 1 | 0.747907 | 0.984375 | 1269.5 | 227671276-227671276 |
| debian-netinst-12.7-12.8 | zstd-max_apply | 1 | 1 | 0.774056 | 1.093750 | 1269.5 | 226254903-226254903 |
| debian-netinst-12.7-12.8 | xdelta3_apply | 1 | 1 | 2.828709 | 2.812500 | 101.6 | 289217165-289217165 |
| debian-netinst-12.7-12.8 | xdelta3-fast_apply | 1 | 1 | 2.881706 | 2.859375 | 101.7 | 289514638-289514638 |
| debian-netinst-12.7-12.8 | xdelta3-max_apply | 1 | 1 | 2.910899 | 2.906250 | 1061.8 | 288997673-288997673 |
| debian-netinst-12.7-12.8 | bsdiff_apply | 1 | 1 | 17.612812 | 17.343750 | 1904.6 | 292861103-292861103 |
| debian-cloud-qcow2 | weld_diff_t20 | 3 | 20 | 6.880320 | 101.421875 | 3074.3 | 194905592-194905592 |
| debian-cloud-qcow2 | weld-fast_diff_t20 | 3 | 20 | 0.679453 | 6.500000 | 1448.5 | 198092309-198092309 |
| debian-cloud-qcow2 | weld-max_diff_t20 | 3 | 20 | 14.664629 | 223.546875 | 2829.2 | 194588550-194588550 |
| debian-cloud-qcow2 | hdiffz_diff_t20 | 3 | 20 | 24.719740 | 228.750000 | 1074.5 | 195430887-195430887 |
| debian-cloud-qcow2 | hdiffz-fast_diff_t20 | 3 | 20 | 1.592843 | 12.843750 | 392.9 | 199138632-199138632 |
| debian-cloud-qcow2 | hdiffz-max_diff_t20 | 3 | 20 | 26.073158 | 209.453125 | 1085.5 | 195095927-195095927 |
| debian-cloud-qcow2 | bidiff_diff_t20 | 3 | 20 | 1.533037 | 17.750000 | 1116.2 | 199398049-199398049 |
| debian-cloud-qcow2 | bidiff-max_diff_t20 | 3 | 20 | 19.840438 | 35.656250 | 1148.6 | 197386301-197386301 |
| debian-cloud-qcow2 | zstd_diff_t1 | 1 | 1 | 100.413283 | 100.218750 | 1280.9 | 197163586-197163586 |
| debian-cloud-qcow2 | zstd-fast_diff_t1 | 1 | 1 | 1.227484 | 1.515625 | 887.8 | 199489087-199489087 |
| debian-cloud-qcow2 | zstd-max_diff_t1 | 1 | 1 | 199.252667 | 198.375000 | 1935.4 | 196395892-196395892 |
| debian-cloud-qcow2 | xdelta3_diff_t1 | 1 | 1 | 88.346881 | 87.984375 | 424.2 | 272750159-272750159 |
| debian-cloud-qcow2 | xdelta3-fast_diff_t1 | 1 | 1 | 83.311723 | 82.859375 | 181.9 | 273364942-273364942 |
| debian-cloud-qcow2 | xdelta3-max_diff_t1 | 1 | 1 | 63.480830 | 63.234375 | 2664.2 | 196370998-196370998 |
| debian-cloud-qcow2 | bsdiff_diff_t1 | 1 | 1 | 889.893798 | 883.843750 | 7587.3 | 198511043-198511043 |
| debian-cloud-qcow2 | weld_apply | 3 | auto | 0.207596 | 1.890625 | 1224.9 | 194905592-194905592 |
| debian-cloud-qcow2 | weld-fast_apply | 3 | auto | 0.204663 | 1.875000 | 1229.1 | 198092309-198092309 |
| debian-cloud-qcow2 | weld-max_apply | 3 | auto | 2.014158 | 7.640625 | 1224.6 | 194588550-194588550 |
| debian-cloud-qcow2 | weld-mem_apply | 3 | auto | 0.704181 | 0.890625 | 59.3 | 194905592-194905592 |
| debian-cloud-qcow2 | hdiffz_apply | 3 | 1 | 0.446130 | 0.453125 | 21.1 | 195430887-195430887 |
| debian-cloud-qcow2 | hdiffz-fast_apply | 3 | 1 | 0.333766 | 0.328125 | 20.9 | 199138632-199138632 |
| debian-cloud-qcow2 | hdiffz-max_apply | 3 | 1 | 6.146209 | 6.125000 | 28.8 | 195095927-195095927 |
| debian-cloud-qcow2 | bidiff_apply | 3 | 1 | 0.708847 | 0.703125 | 1042.6 | 199398049-199398049 |
| debian-cloud-qcow2 | bidiff-max_apply | 3 | 1 | 0.731997 | 0.734375 | 1040.7 | 197386301-197386301 |
| debian-cloud-qcow2 | hdiffz_apply_t2 | 3 | 2 | 0.457633 | 0.531250 | 21.5 | 195430887-195430887 |
| debian-cloud-qcow2 | hdiffz_apply_t3 | 3 | 3 | 0.474924 | 0.656250 | 21.6 | 195430887-195430887 |
| debian-cloud-qcow2 | hdiffz_apply_t4 | 3 | 4 | 0.511711 | 0.718750 | 21.6 | 195430887-195430887 |
| debian-cloud-qcow2 | hdiffz_apply_t5 | 3 | 5 | 0.514569 | 0.796875 | 21.6 | 195430887-195430887 |
| debian-cloud-qcow2 | hdiffz-fast_apply_t2 | 3 | 2 | 0.341629 | 0.421875 | 21.3 | 199138632-199138632 |
| debian-cloud-qcow2 | hdiffz-fast_apply_t3 | 3 | 3 | 0.327582 | 0.515625 | 21.3 | 199138632-199138632 |
| debian-cloud-qcow2 | hdiffz-fast_apply_t4 | 3 | 4 | 0.362563 | 0.546875 | 21.3 | 199138632-199138632 |
| debian-cloud-qcow2 | hdiffz-fast_apply_t5 | 3 | 5 | 0.365188 | 0.640625 | 21.3 | 199138632-199138632 |
| debian-cloud-qcow2 | hdiffz-max_apply_t2 | 3 | 2 | 6.025050 | 6.250000 | 29.2 | 195095927-195095927 |
| debian-cloud-qcow2 | hdiffz-max_apply_t3 | 3 | 3 | 6.031862 | 6.281250 | 29.2 | 195095927-195095927 |
| debian-cloud-qcow2 | hdiffz-max_apply_t4 | 3 | 4 | 6.070927 | 6.484375 | 29.3 | 195095927-195095927 |
| debian-cloud-qcow2 | hdiffz-max_apply_t5 | 3 | 5 | 6.057059 | 6.390625 | 29.3 | 195095927-195095927 |
| debian-cloud-qcow2 | bidiff_apply_t20 | 3 | 20 | 0.227520 | 2.250000 | 1058.4 | 199398049-199398049 |
| debian-cloud-qcow2 | bidiff-max_apply_t20 | 3 | 20 | 0.226951 | 2.281250 | 1053.1 | 197386301-197386301 |
| debian-cloud-qcow2 | zstd_apply | 1 | 1 | 0.549290 | 0.796875 | 852.0 | 197163586-197163586 |
| debian-cloud-qcow2 | zstd-fast_apply | 1 | 1 | 0.511814 | 0.687500 | 852.0 | 199489087-199489087 |
| debian-cloud-qcow2 | zstd-max_apply | 1 | 1 | 0.536383 | 0.875000 | 852.0 | 196395892-196395892 |
| debian-cloud-qcow2 | xdelta3_apply | 1 | 1 | 3.159110 | 3.171875 | 101.5 | 272750159-272750159 |
| debian-cloud-qcow2 | xdelta3-fast_apply | 1 | 1 | 3.133343 | 3.109375 | 101.7 | 273364942-273364942 |
| debian-cloud-qcow2 | xdelta3-max_apply | 1 | 1 | 2.839005 | 2.812500 | 549.8 | 196370998-196370998 |
| debian-cloud-qcow2 | bsdiff_apply | 1 | 1 | 11.961775 | 11.796875 | 1281.6 | 198511043-198511043 |
| obs-pdb-32.0.0-32.0.1 | weld_diff_t20 | 3 | 20 | 5.439281 | 69.093750 | 1745.8 | 10052717-10052717 |
| obs-pdb-32.0.0-32.0.1 | weld-fast_diff_t20 | 3 | 20 | 0.469872 | 6.500000 | 690.2 | 12453150-12453150 |
| obs-pdb-32.0.0-32.0.1 | weld-max_diff_t20 | 3 | 20 | 7.419568 | 85.859375 | 1672.3 | 9349657-9349657 |
| obs-pdb-32.0.0-32.0.1 | hdiffz_diff_t20 | 3 | 20 | 19.152667 | 58.406250 | 920.6 | 11133464-11133464 |
| obs-pdb-32.0.0-32.0.1 | hdiffz-fast_diff_t20 | 3 | 20 | 5.131895 | 13.968750 | 113.0 | 24523218-24523218 |
| obs-pdb-32.0.0-32.0.1 | hdiffz-max_diff_t20 | 3 | 20 | 17.038991 | 60.250000 | 922.0 | 10372978-10372978 |
| obs-pdb-32.0.0-32.0.1 | bidiff_diff_t20 | 3 | 20 | 0.806401 | 7.078125 | 630.2 | 16140512-16140512 |
| obs-pdb-32.0.0-32.0.1 | bidiff-max_diff_t20 | 3 | 20 | 61.719420 | 67.421875 | 662.2 | 13500316-13500316 |
| obs-pdb-32.0.0-32.0.1 | zstd_diff_t1 | 1 | 1 | 75.836514 | 75.703125 | 707.4 | 16484188-16484188 |
| obs-pdb-32.0.0-32.0.1 | zstd-fast_diff_t1 | 1 | 1 | 1.093149 | 1.125000 | 509.0 | 27956874-27956874 |
| obs-pdb-32.0.0-32.0.1 | zstd-max_diff_t1 | 1 | 1 | 250.721062 | 249.812500 | 1280.1 | 13251298-13251298 |
| obs-pdb-32.0.0-32.0.1 | xdelta3_diff_t1 | 1 | 1 | 28.080387 | 28.015625 | 410.6 | 18519180-18519180 |
| obs-pdb-32.0.0-32.0.1 | xdelta3-fast_diff_t1 | 1 | 1 | 9.270683 | 9.265625 | 169.4 | 29167711-29167711 |
| obs-pdb-32.0.0-32.0.1 | xdelta3-max_diff_t1 | 1 | 1 | 29.525322 | 29.406250 | 1371.1 | 18830441-18830441 |
| obs-pdb-32.0.0-32.0.1 | bsdiff_diff_t1 | 1 | 1 | 177.456744 | 177.015625 | 4372.5 | 11983628-11983628 |
| obs-pdb-32.0.0-32.0.1 | weld_apply | 3 | auto | 0.090705 | 1.062500 | 527.0 | 10052717-10052717 |
| obs-pdb-32.0.0-32.0.1 | weld-fast_apply | 3 | auto | 0.089559 | 1.046875 | 531.6 | 12453150-12453150 |
| obs-pdb-32.0.0-32.0.1 | weld-max_apply | 3 | auto | 0.298729 | 1.453125 | 526.3 | 9349657-9349657 |
| obs-pdb-32.0.0-32.0.1 | weld-mem_apply | 3 | auto | 0.552868 | 0.656250 | 48.1 | 10052717-10052717 |
| obs-pdb-32.0.0-32.0.1 | hdiffz_apply | 3 | 1 | 0.736606 | 0.734375 | 21.0 | 11133464-11133464 |
| obs-pdb-32.0.0-32.0.1 | hdiffz-fast_apply | 3 | 1 | 0.604418 | 0.593750 | 21.1 | 24523218-24523218 |
| obs-pdb-32.0.0-32.0.1 | hdiffz-max_apply | 3 | 1 | 1.320893 | 1.296875 | 28.9 | 10372978-10372978 |
| obs-pdb-32.0.0-32.0.1 | bidiff_apply | 3 | 1 | 0.486477 | 0.484375 | 507.6 | 16140512-16140512 |
| obs-pdb-32.0.0-32.0.1 | bidiff-max_apply | 3 | 1 | 0.462158 | 0.453125 | 505.1 | 13500316-13500316 |
| obs-pdb-32.0.0-32.0.1 | hdiffz_apply_t2 | 3 | 2 | 0.752231 | 0.828125 | 21.5 | 11133464-11133464 |
| obs-pdb-32.0.0-32.0.1 | hdiffz_apply_t3 | 3 | 3 | 0.748222 | 0.843750 | 21.5 | 11133464-11133464 |
| obs-pdb-32.0.0-32.0.1 | hdiffz_apply_t4 | 3 | 4 | 0.757328 | 0.890625 | 21.5 | 11133464-11133464 |
| obs-pdb-32.0.0-32.0.1 | hdiffz_apply_t5 | 3 | 5 | 0.756332 | 0.843750 | 21.6 | 11133464-11133464 |
| obs-pdb-32.0.0-32.0.1 | hdiffz-fast_apply_t2 | 3 | 2 | 0.633024 | 0.671875 | 21.5 | 24523218-24523218 |
| obs-pdb-32.0.0-32.0.1 | hdiffz-fast_apply_t3 | 3 | 3 | 0.605464 | 0.734375 | 21.5 | 24523218-24523218 |
| obs-pdb-32.0.0-32.0.1 | hdiffz-fast_apply_t4 | 3 | 4 | 0.648415 | 0.781250 | 21.6 | 24523218-24523218 |
| obs-pdb-32.0.0-32.0.1 | hdiffz-fast_apply_t5 | 3 | 5 | 0.635317 | 0.750000 | 21.6 | 24523218-24523218 |
| obs-pdb-32.0.0-32.0.1 | hdiffz-max_apply_t2 | 3 | 2 | 1.333368 | 1.406250 | 29.2 | 10372978-10372978 |
| obs-pdb-32.0.0-32.0.1 | hdiffz-max_apply_t3 | 3 | 3 | 1.196107 | 1.484375 | 29.3 | 10372978-10372978 |
| obs-pdb-32.0.0-32.0.1 | hdiffz-max_apply_t4 | 3 | 4 | 1.226773 | 1.562500 | 29.3 | 10372978-10372978 |
| obs-pdb-32.0.0-32.0.1 | hdiffz-max_apply_t5 | 3 | 5 | 1.229426 | 1.531250 | 29.3 | 10372978-10372978 |
| obs-pdb-32.0.0-32.0.1 | bidiff_apply_t20 | 3 | 20 | 0.128663 | 1.343750 | 524.8 | 16140512-16140512 |
| obs-pdb-32.0.0-32.0.1 | bidiff-max_apply_t20 | 3 | 20 | 0.127797 | 1.250000 | 520.2 | 13500316-13500316 |
| obs-pdb-32.0.0-32.0.1 | zstd_apply | 1 | 1 | 0.375542 | 0.593750 | 492.0 | 16484188-16484188 |
| obs-pdb-32.0.0-32.0.1 | zstd-fast_apply | 1 | 1 | 0.376305 | 0.593750 | 492.0 | 27956874-27956874 |
| obs-pdb-32.0.0-32.0.1 | zstd-max_apply | 1 | 1 | 0.366531 | 0.546875 | 492.0 | 13251298-13251298 |
| obs-pdb-32.0.0-32.0.1 | xdelta3_apply | 1 | 1 | 1.740897 | 1.734375 | 88.2 | 18519180-18519180 |
| obs-pdb-32.0.0-32.0.1 | xdelta3-fast_apply | 1 | 1 | 2.425058 | 2.390625 | 91.2 | 29167711-29167711 |
| obs-pdb-32.0.0-32.0.1 | xdelta3-max_apply | 1 | 1 | 1.795669 | 1.796875 | 280.2 | 18830441-18830441 |
| obs-pdb-32.0.0-32.0.1 | bsdiff_apply | 1 | 1 | 2.157670 | 2.093750 | 746.5 | 11983628-11983628 |

Whole-update paired totals (sum each round across files before forming its ratio; peak memory is the largest per-file peak):

| update | measured files | selection | operation | window | weld patch bytes | hdiff patch bytes | median time ratio | MAD | 95% CI | weld peak MiB | hdiff peak MiB |
|---|---:|---|---|---:|---:|---:|---:|---:|---|---:|---:|

Small files (new file at most 1 MiB), individual paired apply ratios:

- courgette-setup (965632 bytes): window 1: 1.391, MAD 0.018
- courgette-chrome64 (831488 bytes): window 1: 1.164, MAD 0.026
- micropython-esp8266 (633048 bytes): window 1: 0.855, MAD 0.023
