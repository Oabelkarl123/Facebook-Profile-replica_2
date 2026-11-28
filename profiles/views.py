import uuid

from django.shortcuts import render, redirect
from django.contrib import messages
from PIL import Image
from vercel.blob import sync as blob

from .models import Profile


def profile_page(request):
    profile = Profile.objects.first()

    if profile is None:
        profile = Profile.objects.create(name="Karlo")

    if request.method == "POST":
        uploaded_file = request.FILES.get("profile_picture")

        if not uploaded_file:
            messages.error(request, "Please choose an image first.")
            return redirect("/")

        if uploaded_file.size > 4 * 1024 * 1024:
            messages.error(request, "Image must be 4 MB or smaller.")
            return redirect("/")

        try:
            # Verify that the uploaded file is actually an image.
            image = Image.open(uploaded_file)
            image.verify()

            image_format = image.format
            allowed_formats = {
                "JPEG": ("jpg", "image/jpeg"),
                "PNG": ("png", "image/png"),
                "WEBP": ("webp", "image/webp"),
            }

            if image_format not in allowed_formats:
                messages.error(request, "Only JPG, PNG, and WEBP images are allowed.")
                return redirect("/")

            extension, content_type = allowed_formats[image_format]
            uploaded_file.seek(0)

            filename = f"profile-pictures/{uuid.uuid4().hex}.{extension}"

            # Upload the actual image to Vercel Blob.
            uploaded = blob.put_blob(
                filename,
                uploaded_file.read(),
                access="public",
                content_type=content_type,
                add_random_suffix=True,
            )

            # Save its public URL in the database.
            profile.profile_picture_url = uploaded.url
            profile.save(update_fields=["profile_picture_url"])

            messages.success(request, "Profile picture uploaded successfully!")

        except Exception as error:
            print("PROFILE UPLOAD ERROR:", str(error))
            messages.error(request, "Upload failed. Please check your Blob storage settings.")

        return redirect("/")

    return render(
        request,
        "profiles/profile.html",
        {"profile": profile}
    )
