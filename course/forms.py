from django import forms
from .models import Course

class courseform(forms.ModelForm):
    class Meta:
        model=Course
        fields = {'course_code',
                  'course_name',
                  'description',
                  'instructor',
                  'duration',
                  'credit'}
        
    def clean_course_name(self):
        course_name=self.cleaned_data['course_name']

        if len(course_name)<3:
            raise forms.ValidationError("Course Name must have greater then 3 letters.")
        return course_name
    
    def clean_duration(self):
        course_duration=self.cleaned_data['duration']

        if course_duration<=0:
            raise forms.ValidationError("Course Duration must be greater or equal to 1.")
        return course_duration
    
    def clean_credit(self):
        course_credit=self.cleaned_data['credit']

        if course_credit not in range(1,50):
            raise forms.ValidationError("Course credit is between 1 to 50")
        return course_credit