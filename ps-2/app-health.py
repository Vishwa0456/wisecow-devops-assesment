import sys
import urllib.request
import urllib.error

if len(sys.argv) != 2:
    print("Usage: python3 app_health.py <URL>")
    sys.exit(1)

url = sys.argv[1]

print("\n========== APPLICATION HEALTH CHECK ==========")
print("Application URL:", url)

try:
    request = urllib.request.Request(
        url,
        method="GET",
        headers={"User-Agent": "Python Health Checker"}
    )

    response = urllib.request.urlopen(request, timeout=10)

    status_code = response.getcode()

    print("HTTP Status Code:", status_code)

    if 200 <= status_code < 300:
        print("Application Status: UP")
    else:
        print("Application Status: DOWN")

except urllib.error.HTTPError as error:
    print("HTTP Status Code:", error.code)
    print("Application Status: DOWN")

except urllib.error.URLError as error:
    print("Connection Error:", error.reason)
    print("Application Status: DOWN")

except TimeoutError:
    print("Error: Request timed out.")
    print("Application Status: DOWN")

except Exception as error:
    print("Error:", error)
    print("Application Status: DOWN")

print("==============================================")

