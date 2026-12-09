from django import forms
from .models import Confession

class ConfessionForm(forms.ModelForm):
    class Meta:
        model = Confession
        fields = ['category', 'content']
        widgets = {
            'category': forms.Select(attrs={
                'class': 'w-full bg-[#0D0F17] border border-white/10 text-white rounded-xl p-3 text-sm focus:outline-none focus:border-purple-500 focus:ring-1 focus:ring-purple-500 transition-all cursor-pointer'
            }),
            'content': forms.Textarea(attrs={
                'class': 'w-full bg-[#0D0F17] border border-white/10 text-white rounded-xl p-4 text-sm focus:outline-none focus:border-purple-500 focus:ring-1 focus:ring-purple-500 transition-all resize-none placeholder-gray-500',
                'rows': 4,
                'placeholder': 'Share what\'s on your mind anonymously... (e.g., college stress, placement fear, secret thoughts). Zero identity tracked.'
            }),
        }

    def clean_content(self):
        content = self.cleaned_data.get('content')
        if len(content.strip()) < 10:
            raise forms.ValidationError("Confession too short! Minimum 10 characters required.")
        return content