from django.urls import path
from . import views

urlpatterns = [
    # Home: Display all workshops
    path('', views.home, name='home'),

    # Workshop details
    path('workshop/<int:pk>/', views.workshop_detail,
         name='workshop_detail'),

    # Create workshop
    path('workshop/create/', views.workshop_create,
         name='workshop_create'),

    # Update workshop
    path('workshop/<int:pk>/edit/', views.workshop_update,
         name='workshop_update'),

    # Delete workshop
    path('workshop/<int:pk>/delete/', views.workshop_delete,
         name='workshop_delete'),
    
    path('signup/', views.signup, name='signup'),

    path('login/', views.user_login, name='login'),

    path('logout/', views.user_logout, name='logout'),
    
    path('profile/', views.profile_update, name='profile_update'),

    path('profile/remove/', views.profile_remove, name='profile_remove'),
]