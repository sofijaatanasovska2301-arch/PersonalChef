from django import forms
from personalchef.formutils import BootstrapFormMixin
from .models import Message


class MessageForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Message
        fields = ['content']
        widgets = {
            'content': forms.Textarea(attrs={'rows': 2, 'placeholder': 'Type your message...', 'class': 'form-control'}),
        }
        labels = {'content': ''}