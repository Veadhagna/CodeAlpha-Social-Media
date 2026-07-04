
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from .models import Post, Profile, Comment, Like, Follow
from .forms import ProfileForm

from django.db.models import Q

@login_required
def home(request):

    # Create a new post
    if request.method == "POST":

        content = request.POST.get("content")
        image = request.FILES.get("image")

        if content:

            Post.objects.create(
                user=request.user,
                content=content,
                image=image
            )

        return redirect("home")

    # Users that the current user follows
    following_users = Follow.objects.filter(
        follower=request.user
    ).values_list(
        "following",
        flat=True
    )

    # Show own posts + followed users' posts
    posts = Post.objects.filter(
        Q(user=request.user) |
        Q(user__in=following_users)
    ).order_by("-created_at")

    return render(
        request,
        "social/home.html",
        {
            "posts": posts,
        }
    )
    
@login_required
def edit_profile(request):

    profile = request.user.profile

    if request.method == "POST":

        form = ProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if form.is_valid():
            form.save()
            return redirect("/")

    else:
        form = ProfileForm(instance=profile)

    return render(
        request,
        "social/edit_profile.html",
        {
            "form": form
        }
    )
    
@login_required
def like_post(request, post_id):

    post = Post.objects.get(id=post_id)

    if request.user in post.likes.all():
        post.likes.remove(request.user)
    else:
        post.likes.add(request.user)

    return redirect("/")

@login_required
def add_comment(request, post_id):

    post = get_object_or_404(Post, id=post_id)

    if request.method == "POST":

        text = request.POST.get("text")

        if text:

            Comment.objects.create(
                post=post,
                user=request.user,
                text=text
            )

    return redirect("home")

@login_required
def delete_post(request, post_id):

    post = Post.objects.get(id=post_id)

    if request.method == "POST" and post.user == request.user:
        post.delete()

    return redirect("/")

from django.contrib.auth.decorators import login_required

@login_required
def like_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if request.user in post.likes.all():
        post.likes.remove(request.user)
    else:
        post.likes.add(request.user)

    return redirect('/')






@login_required
def user_profile(request, username):
    user = get_object_or_404(User, username=username)

    posts = Post.objects.filter(user=user).order_by("-created_at")

    is_following = Follow.objects.filter(
        follower=request.user,
        following=user
    ).exists()

    followers_count = Follow.objects.filter(
        following=user
    ).count()

    following_count = Follow.objects.filter(
        follower=user
    ).count()
    
    likes_received = 0

    for post in posts:
        likes_received += post.likes.count()

    return render(
        request,
        "social/profile.html",
        {
            "profile": user.profile,
            "posts": posts,
            "is_following": is_following,
            "followers_count": followers_count,
            "following_count": following_count,
            "likes_received": likes_received,
        }
    )
    



@login_required
def follow_user(request, username):
    user_to_follow = get_object_or_404(User, username=username)

    if request.user != user_to_follow:

        follow = Follow.objects.filter(
            follower=request.user,
            following=user_to_follow
        )

        if follow.exists():
            follow.delete()
        else:
            Follow.objects.create(
                follower=request.user,
                following=user_to_follow
            )

    return redirect("user_profile", username=username)

@login_required
def delete_comment(request, comment_id):

    comment = get_object_or_404(
        Comment,
        id=comment_id
    )

    if comment.user == request.user:
        comment.delete()

    return redirect("home")

@login_required
def search_users(request):

    query = request.GET.get("q")

    users = User.objects.none()

    if query:
        users = User.objects.filter(
            username__icontains=query
        )

    return render(
        request,
        "social/search.html",
        {
            "users": users,
            "query": query,
        },
    )
    
@login_required
def edit_post(request, post_id):

    post = get_object_or_404(
        Post,
        id=post_id,
        user=request.user
    )

    if request.method == "POST":

        post.content = request.POST.get("content")

        image = request.FILES.get("image")

        if image:
            post.image = image

        post.save()

        return redirect("home")

    return render(
        request,
        "social/edit_post.html",
        {
            "post": post
        }
    )