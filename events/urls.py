
from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('workshop/<int:pk>/',
         views.workshop_detail,
         name='workshop_detail'),

    path('workshop/create/',
         views.workshop_create,
         name='workshop_create'),

    path('workshop/<int:pk>/update/',
         views.workshop_update,
         name='workshop_update'),

    path('workshop/<int:pk>/delete/',
         views.workshop_delete,
         name='workshop_delete'),

    path('signup/',
         views.signup_view,
         name='signup'),

    path('login/',
         views.login_view,
         name='login'),

    path('logout/',
         views.logout_view,
         name='logout'),

    path('profile/',
         views.profile_view,
         name='profile'),
]
