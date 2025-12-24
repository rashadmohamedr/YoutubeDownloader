from django import forms

class VideoDownloadForm(forms.Form):
    url = forms.URLField(
        label="Video URL",
        widget=forms.TextInput(attrs={"placeholder": "Paste video URL here"})
    )
    res = forms.ChoiceField(
        label="Resolution",
        choices=[
        ('144', '144p'),
        ('240', '240p'),
        ('360', '360p'),
        ('480', '480p'),
        ('720', '720p'),
        ('1080', '1080p'),
    ],
        initial='240',
        widget=forms.Select()
    )
