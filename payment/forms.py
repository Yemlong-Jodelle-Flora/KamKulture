from django import forms

class PaymentForm(forms.Form):
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['firstname'].required =True
        self.fields['lastname'].required =True
        self.fields['phone'].required =True
        self.fields['email'].required =True
        
        
    
    firstname = forms.CharField(widget=forms.TextInput(
        attrs={'class':'form-control mb-3', 'placeholder':'firstname', 'id':'first'}
        ))
    lastname = forms.CharField(widget=forms.TextInput(
        attrs={'class':'form-control mb-3', 'placeholder':'lastname', 'id':'last'}
        ))
    email = forms.EmailField(widget=forms.TextInput(
        attrs={'class':'form-control mb-3', 'placeholder':'email', 'id':'email'}
        ))
    phone = forms.IntegerField(widget=forms.TextInput(
        attrs={'class':'form-control mb-3', 'placeholder':'payment number', 'id':'number'}
        ))
    
    
    def clean_firstname(self):
        firstname = self.cleaned_data['firstname']
        if len(firstname) <= 3:
            raise forms.ValidationError("firstname is too short")
        return firstname
    
    def clean_lastname(self):
        lastname = self.cleaned_data['lastname']
        if len(lastname) <= 3:
            raise forms.ValidationError("lastname is too short")
        return lastname
    
    