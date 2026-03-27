from django.urls import path

from personal_diary import views

urlpatterns = [
    path("",views.EntryListView.as_view(),name="entry-list"),
    path("entry-create/",views.EntryCreateView.as_view(),name="entry-create"),
    path("entry-update/<int:pk>/",views.EntryUpdateView.as_view(),name="entry-update"),
    path("entry-delete/<int:pk>/",views.EntryDeleteView.as_view(),name="entry-delete")
]