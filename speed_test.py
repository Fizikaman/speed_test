import argparse
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


BYTES_IN_MB = 1024 * 1024


def measure_speed(url: str, requests_count: int = 10, timeout: int = 60) -> None:
    total_time = 0.0
    total_bytes = 0
    successful_requests = 0

    for i in range(1, requests_count + 1):
        request = Request(url, headers={"User-Agent": "internet-speed-meter/1.0"})

        print(f"Request {i}...")
        start = time.perf_counter()

        try:
            with urlopen(request, timeout=timeout) as response:
                data = response.read()
        except HTTPError as exc:
            print(f"Request {i} failed: HTTP {exc.code}")
            continue
        except URLError as exc:
            print(f"Request {i} failed: {exc.reason}")
            continue
        except TimeoutError:
            print(f"Request {i} failed: timeout")
            continue

        elapsed = time.perf_counter() - start
        downloaded_bytes = len(data)

        total_time += elapsed
        total_bytes += downloaded_bytes
        successful_requests += 1

        print(
            f"Request {i}: "
            f"{elapsed:.2f} sec, "
            f"{downloaded_bytes / BYTES_IN_MB:.2f} MB"
        )

    print("*" * 50)

    if successful_requests == 0:
        print("No successful requests. Speed cannot be calculated.")
        return

    avg_time = total_time / successful_requests
    total_mb = total_bytes / BYTES_IN_MB
    speed_mbs = total_mb / total_time

    print(f"Successful requests: {successful_requests}/{requests_count}")
    print(f"Average request time: {avg_time:.2f} sec")
    print(f"Downloaded: {total_mb:.2f} MB")
    print(f"Total time: {total_time:.2f} sec")
    print(f"Speed: {speed_mbs:.2f} MB/s")


def positive_int(value: str) -> int:
    parsed_value = int(value)

    if parsed_value <= 0:
        raise argparse.ArgumentTypeError("value must be greater than 0")

    return parsed_value


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Simple internet download speed meter"
    )

    parser.add_argument(
        "url",
        help="URL of a large file or image to download",
    )

    parser.add_argument(
        "-n",
        "--requests",
        type=positive_int,
        default=10,
        help="Number of requests, default: 10",
    )

    parser.add_argument(
        "-t",
        "--timeout",
        type=positive_int,
        default=60,
        help="Request timeout in seconds, default: 60",
    )

    args = parser.parse_args()

    measure_speed(
        url=args.url,
        requests_count=args.requests,
        timeout=args.timeout,
    )


if __name__ == "__main__":
    main()