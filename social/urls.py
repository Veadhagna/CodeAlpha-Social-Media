from django.urls import path
from . import views
from django.contrib.auth.views import LogoutView

urlpatterns = [
    path("", views.home, name="home"),

    path("profile/edit/", views.edit_profile, name="edit_profile"),

    path("like/<int:post_id>/", views.like_post, name="like_post"),

    path("comment/<int:post_id>/", views.add_comment, name="add_comment"),

    path("delete/<int:post_id>/", views.delete_post, name="delete_post"),

    path("user/<str:username>/", views.user_profile, name="user_profile"),

    path("follow/<str:username>/", views.follow_user, name="follow_user"),
    
    path(
    "comment/delete/<int:comment_id>/",
    views.delete_comment,
    name="delete_comment"
    ),
    path(
    "search/",
    views.search_users,
    name="search_users"
    ),
    path(
    "edit/<int:post_id>/",
    views.edit_post,
    name="edit_post"
),


    
    path(
        "logout/",
        LogoutView.as_view(next_page="login"),
        name="logout",
    ),
    
]