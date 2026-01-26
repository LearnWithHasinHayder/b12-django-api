from django.urls import path
from . import views

app_name = 'notes'

urlpatterns = [
    path('',views.note_list, name="note_list"),
    path('<int:note_id>/',views.note_detail, name="note_detail"),
    # path('home/',views.index)
    path('search/', views.note_search, name='note_search')
]
