from django.contrib import admin
from django.urls import include, path
from django.views.generic import TemplateView
from testApp.views import home, signup, social_hub, like_post, delete_post, add_comment, profile
from django.conf import settings
from django.conf.urls.static import static
from testApp.views import edit_profile

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/signup/', signup, name='signup'),
    path('accounts/', include('django.contrib.auth.urls')),
    path('', TemplateView.as_view(template_name='home.html'), name='home'),

    path('social/', social_hub, name='social_hub'),
    path('social/like/<int:post_id>/', like_post, name='like_post'),
    path('social/delete/<int:post_id>/', delete_post, name='delete_post'),
    path('social/comment/<int:post_id>/', add_comment, name='add_comment'),
    path('profile/edit/', edit_profile, name='edit_profile'),
    path('profile/<str:username>/', profile, name='profile'),
    path('profile/<str:username>/', profile, name='profile'),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)