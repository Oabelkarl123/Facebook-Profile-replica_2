
import uuid

from django.shortcuts import render, redirect
from django.contrib import messages
from PIL import Image
from vercel.blob import sync as blob

from .models import Profile


def profile_page(request):
    profile = Profile.objects.first()

    if profile is None:
        messages.error(request, "Profile not found.")
        return redirect("/")

    # TEMPORARILY UPDATE EXISTING PROFILE INFORMATION
    profile.bio = "Nc."
    profile.workplace = "CK"
    profile.education = "College"
    profile.location = "Philippines"
    profile.save()

    if request.method == "POST":
        uploaded_file = request.FILES.get("profile_picture")

        if not uploaded_file:
            messages.error(request, "Please choose an image first.")
            return redirect("/")

        if uploaded_file.size > 4 * 1024 * 1024:
            messages.error(request, "Image must be 4 MB or smaller.")
            return redirect("/")

        try:
            # Validate the image.
            image = Image.open(uploaded_file)
            image_format = image.format
            image.verify()

            allowed_formats = {
                "JPEG": ("jpg", "image/jpeg"),
                "PNG": ("png", "image/png"),
                "WEBP": ("webp", "image/webp"),
            }

            if image_format not in allowed_formats:
                messages.error(
                    request,
                    "Only JPG, PNG, and WEBP images are allowed."
                )
                return redirect("/")

            extension, content_type = allowed_formats[image_format]
            uploaded_file.seek(0)

            # Upload image to Vercel Blob.
            filename = f"profile-pictures/{uuid.uuid4().hex}.{extension}"

            uploaded = blob.put_blob(
                filename,
                uploaded_file.read(),
                access="public",
                content_type=content_type,
                add_random_suffix=True,
            )

            # Save image URL in Blob storage.
            blob.put_blob(
                "profile-data/profile-picture-url.txt",
                uploaded.url.encode("utf-8"),
                access="public",
                content_type="text/plain",
                allow_overwrite=True,
            )

            messages.success(
                request,
                "Profile picture uploaded successfully!"
            )

        except Exception as error:
            print("PROFILE UPLOAD ERROR:", repr(error))
            messages.error(request, f"Upload failed: {str(error)}")

        return redirect("/")

    # Retrieve saved image URL from Blob storage.
    picture_url = None

    try:
        saved_blob = blob.get_blob(
            "profile-data/profile-picture-url.txt",
            access="public",
        )

        if saved_blob:
            picture_url = saved_blob.body.decode("utf-8")

    except Exception as error:
        print("PROFILE PICTURE RETRIEVAL ERROR:", repr(error))

    return render(
        request,
        "profiles/profile.html",
        {
            "profile": profile,
            "profile_picture_url": picture_url,
        }
    )
