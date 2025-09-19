from django import forms

class feedback(forms.Form):
    name=forms.CharField()
    rollno=forms.IntegerField()
    bot_handler=forms.CharField(required=False,widget=forms.HiddenInput)
    def clean(self):
        t=super().clean()
        bot_value=t['bot_handler']
        if len(bot_value)>0:
            raise forms.ValidationError("request from BOT can't proceed")