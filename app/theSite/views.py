from django.shortcuts import render
from theSite.services import download, fetch_info
from theSite.forms import VideoDownloadForm

# Create your views here.
def Index(request):
    if request.method == 'POST':
        action = request.POST.get("action")
        url = request.POST.get("url")
        
        if action == "download":
            return download(request)
        
        if action == "info" and url:
            video_info = fetch_info(url)
            form = VideoDownloadForm(initial={'url': url})
            return render(request, 'index.html', {
                "form": form, 
                "video_info": video_info, 
                "url": url
            })
    
    form = VideoDownloadForm()
    return render(request, 'index.html', {"form": form})

