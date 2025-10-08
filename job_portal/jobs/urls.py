from django.urls import path
from . import views

urlpatterns=[
    path('',views.jobDetails),
    path('jobs/',views.jobDetails),
    path('application/<int:pk>/',views.jobApplication),
    path('applied/',views.applied_job),
    path('update/<int:pk>/', views.jobUpdate),
    path('delete/<int:pk>/', views.jobDelete),
]