from django.urls import path
from . import views

app_name = 'newnotes'

urlpatterns = [
    path('hello/', views.hello_world, name='hello_world'),
    path('hello-api/', views.HelloWorldAPIView.as_view(), name='hello_world_api'),
    path('notes/', views.note_list, name='note_list'),
    path('notes/<int:note_id>/', views.NoteDetail.as_view(), name='note_details')
]
