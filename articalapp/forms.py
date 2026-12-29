from django import forms

from .models import Article


class ArticleCreateForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ("title", "category", "excerpt", "content", "image", "image_url")
        widgets = {
            "title": forms.TextInput(
                attrs={"placeholder": "Give your story a clear, specific title"}
            ),
            "excerpt": forms.Textarea(
                attrs={
                    "rows": 3,
                    "placeholder": "Summarize the key idea in one or two sentences",
                }
            ),
            "content": forms.Textarea(
                attrs={
                    "rows": 12,
                    "placeholder": "Start with the key takeaway, then support it with real examples...",
                }
            ),
            "image": forms.ClearableFileInput(
                attrs={"accept": "image/*"},
            ),
            "image_url": forms.URLInput(
                attrs={"placeholder": "https://example.com/image.jpg"}
            ),
        }
        help_texts = {
            "image": "Upload a cover image. Supported image formats are validated.",
            "image_url": "Optional. Use this if you prefer an image link instead.",
        }

    def clean(self):
        cleaned_data = super().clean()
        if not cleaned_data.get("image") and not cleaned_data.get("image_url"):
            self.add_error("image", "Upload a cover image or provide an image URL.")
        return cleaned_data
