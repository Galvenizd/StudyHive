from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from django.contrib.auth.models import User

from .models import Post, Comment, Profile
from .forms import SignUpForm, ProfilePictureForm


def home(request):
    posts = []
    if request.user.is_authenticated:
        posts = Post.objects.all().order_by('-created_at')
    return render(request, 'home.html', {'posts': posts})

def signup(request):
    """Create a new account, log the user in, and send them to the home page."""
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = SignUpForm()
    return render(request, 'registration/signup.html', {'form': form})


@login_required
def social_hub(request):
    if request.method == 'POST':
        content = request.POST.get('content', '').strip()

        if content:
            Post.objects.create(author=request.user, content=content)

        return redirect('social_hub')

    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'social_hub.html', {'posts': posts})


@login_required
@require_POST
def like_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if request.user in post.likes.all():
        post.likes.remove(request.user)
    else:
        post.likes.add(request.user)

    return redirect('social_hub')


@login_required
@require_POST
def delete_post(request, post_id):
    post = get_object_or_404(Post, id=post_id, author=request.user)
    post.delete()
    return redirect('social_hub')


@login_required
@require_POST
def add_comment(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    content = request.POST.get('content', '').strip()

    if content:
        Comment.objects.create(
            post=post,
            author=request.user,
            content=content
        )

    return redirect('social_hub')

@login_required
def profile(request, username):
    profile_user = get_object_or_404(User, username=username)
    posts = Post.objects.filter(author=profile_user).order_by('-created_at')
    return render(request, 'profile.html', {
        'profile_user': profile_user,
        'posts': posts,
    })

@login_required
def edit_profile(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = ProfilePictureForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('profile', username=request.user.username)
    else:
        form = ProfilePictureForm(instance=profile)
    return render(request, 'edit_profile.html', {'form': form})