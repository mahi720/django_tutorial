from .views import indexView, aboutView, saveDataView, deleteView, editView
from django.urls import path

urlpatterns = [

    path('', indexView, name='index'),
    path('about/', aboutView, name='about'),
    path('save-data/', saveDataView, name='save_url'),
    path('delete-note/<int:id>', deleteView, name='delete_view'),
    path('edit-note/<int:id>', editView, name='edit_view'),

]

