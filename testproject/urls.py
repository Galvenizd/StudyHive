from django.contrib import admin
from django.urls import include, path
from django.views.generic import TemplateView
from testApp.views import signup, social_hub, like_post, delete_post, add_comment

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/signup/', signup, name='signup'),
    path('accounts/', include('django.contrib.auth.urls')),
    path('', TemplateView.as_view(template_name='home.html'), name='home'),

    path('social/', social_hub, name='social_hub'),
    path('social/like/<int:post_id>/', like_post, name='like_post'),
    path('social/delete/<int:post_id>/', delete_post, name='delete_post'),
    path('social/comment/<int:post_id>/', add_comment, name='add_comment'),
]


from testApp.views import find_students, follow_student

urlpatterns += [
    path('social/students/', find_students, name='find_students'),
    path('social/follow/<int:user_id>/', follow_student, name='follow_student'),
]
