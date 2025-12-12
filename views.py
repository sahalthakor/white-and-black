from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.files.base import ContentFile

from .models import Picture
from .forms import PictureForm

from PIL import Image
from io import BytesIO
from pathlib import Path

# Home: only buttons (Upload / Gallery)
def home(request):
    return render(request, "bw_converter/home.html")

# Upload + Convert to Black & White
def upload_picture(request):
    if request.method == "POST":
        form = PictureForm(request.POST, request.FILES)
        if form.is_valid():
            pic = form.save()                     # save original to MEDIA/originals/

            img = Image.open(pic.original)        # open via storage (no .path)
            bw = img.convert("L")                 # grayscale

            buf = BytesIO()                       # write BW into memory as PNG
            bw.save(buf, format="PNG")
            buf.seek(0)

            original_name = Path(pic.original.name).name         # e.g. cat.jpg
            bw_name = f"bw/bw_{Path(original_name).stem}.png"    # bw/bw_cat.png

            pic.bw_image.save(bw_name, ContentFile(buf.read()), save=True)

            messages.success(request, "✅ Image uploaded & converted to black & white!")
            return redirect("gallery")
    else:
        form = PictureForm()

    return render(request, "bw_converter/upload.html", {"form": form})

# Gallery / list
def picture_list(request):
    pics = Picture.objects.all().order_by("-id")
    return render(request, "bw_converter/gallery.html", {"pics": pics})

# Delete
def delete_picture(request, id):
    pic = get_object_or_404(Picture, id=id)
    pic.delete()
    messages.success(request, "🗑️ Image deleted.")
    return redirect("gallery")
