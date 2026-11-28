from django.contrib import messages
from django.shortcuts import render, redirect
from .forms import ProfilePictureForm
from .models import Profile

def profile_page(request):
    profile, _ = Profile.objects.get_or_create(
        pk=1,
        defaults={
            "name": "Karlo",
            "bio": "Learning, building, and improving every day.",
            "workplace": "CK",
            "education": "College",
            "location": "Philippines",
        },
    )

    if request.method == "POST":
        form = ProfilePictureForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Your profile picture has been updated!")
            return redirect("profile")
        messages.error(request, "Please check the selected image and try again.")
    else:
        form = ProfilePictureForm(instance=profile)

    context = {
        "profile": profile,
        "form": form,
        "friends": [
            {"initial": "M", "name": "Maria Santos"},
            {"initial": "J", "name": "John Dela Cruz"},
            {"initial": "A", "name": "Angela Reyes"},
            {"initial": "M", "name": "Mark Rivera"},
            {"initial": "K", "name": "Kristine Lopez"},
            {"initial": "P", "name": "Paolo Garcia"},
        ],
        "posts": [
            {"time": "2 hrs", "text": "tapos na.", "likes": 24, "comments": 6, "initial": "K"},
            {"time": "Yesterday", "text": "Small progress is still progress.", "likes": 41, "comments": 9, "initial": "K"},
            {"time": "3 days ago", "text": "Arat mag debug 😄", "likes": 18, "comments": 12, "initial": "K"},
        ],
    }
    return render(request, "profiles/profile.html", context)
