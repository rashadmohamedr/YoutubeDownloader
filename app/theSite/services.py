from django.http import StreamingHttpResponse, HttpResponseBadRequest, HttpResponseServerError
import subprocess
import json

def fetch_info(url):
    try:
        cmd = [
            "yt-dlp",
            "-j",
            url,
        ]
        process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        stdout, stderr = process.communicate()
        data = json.loads(stdout.decode())
        return {
            "title": data.get('title', 'Unknown'),
            "image_url": f"https://i.ytimg.com/vi_webp/{data.get('id', '')}/sddefault.webp",
            "description": data.get('description', ''),
            "view_count": data.get('view_count', 0),
        }
    except Exception:
        return None
    

def download(request):
    url = request.POST.get("url")
    height = request.POST.get("res", "720")
    if not url:
        return HttpResponseBadRequest("Missing url parameter")

    # Prefer pre-merged mp4 or best available to ensure immediate streaming
    # bufsize=0 is crucial for real-time piping
    cmd = [
        "yt-dlp",
        "-f", f"best[height<={height}][ext=mp4]/best[height<={height}]/bestvideo[height<={height}]+bestaudio",
        "-o", "-",
        url,
    ]
    process = subprocess.Popen(cmd, stdout=subprocess.PIPE, bufsize=0)
    if process.stdout is None:
        process.kill()
        return HttpResponseServerError("Failed to start downloader")

    stdout = process.stdout

    def generate():
        try:
            # Read smaller chunks for smoother progress updates
            for chunk in iter(lambda: stdout.read(1024 * 8), b""):
                yield chunk
        except GeneratorExit:
            pass  # client disconnected
        finally:
            try:
                stdout.close()
            except Exception:
                pass
            try:
                process.kill()
            except Exception:
                pass
            process.wait()


    response = StreamingHttpResponse(generate(), content_type="video/mp4")
    response["Content-Disposition"] = f"attachment; filename=video.mp4"
    return response
