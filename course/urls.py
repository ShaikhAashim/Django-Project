
from django.urls import path
from course.views import home,course_add,course_detail,course_delete,course_update
urlpatterns = [
    path('',home),
    path('add/',course_add),
    path('view/<int:id>/',course_detail),
    path('delete/<int:id>/',course_delete),
    path('update/<int:id>/',course_update),
]
