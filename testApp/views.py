from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render


def signup(request):
    """Create a new account, log the user in, and send them to the home page."""
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})


from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404
from django.views.decorators.http import require_POST
from .models import Post, Comment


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


from django.contrib.auth.models import User
from .models import Follow


@login_required
def find_students(request):
    search = request.GET.get('search', '')

    students = User.objects.exclude(id=request.user.id)

    if search:
        students = students.filter(username__icontains=search)

    following = Follow.objects.filter(
        follower=request.user
    ).values_list('following_id', flat=True)

    return render(request, 'find_students.html', {
        'students': students,
        'following': following,
        'search': search
    })


@login_required
@require_POST
def follow_student(request, user_id):
    student = get_object_or_404(User, id=user_id)

    if student != request.user:
        follow, created = Follow.objects.get_or_create(
            follower=request.user,
            following=student
        )

        if not created:
            follow.delete()

    return redirect('find_students')
