from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("createpost/", views.createpost, name="createpost"), 
    path("<int:postId>/", views.detail, name="detail"),
    path("<int:postId>/upvote/", views.upvote, name="upvote"),
    path('generate-ai/', views.generate_ai_content, name='generate_ai'),
    path('onboarding/', views.onboarding, name='onboarding'),

]