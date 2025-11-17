from django import forms
import random

def generate_auto_numbers():
    return ",".join(str(n) for n in sorted(random.sample(range(1, 46), 6)))

class PurchaseForm(forms.Form):
    round_no = forms.IntegerField(min_value=1, label="회차")
    mode = forms.ChoiceField(
        choices=[("manual","수동"),("auto","자동")],
        widget=forms.RadioSelect, initial="auto"
    )
    n1 = forms.IntegerField(required=False, min_value=1, max_value=45, label="1")
    n2 = forms.IntegerField(required=False, min_value=1, max_value=45, label="2")
    n3 = forms.IntegerField(required=False, min_value=1, max_value=45, label="3")
    n4 = forms.IntegerField(required=False, min_value=1, max_value=45, label="4")
    n5 = forms.IntegerField(required=False, min_value=1, max_value=45, label="5")
    n6 = forms.IntegerField(required=False, min_value=1, max_value=45, label="6")

    def clean(self):
        cleaned = super().clean()
        if cleaned.get("mode") == "manual":
            nums = [cleaned.get(f"n{i}") for i in range(1,7)]
            if None in nums:
                raise forms.ValidationError("수동 선택은 6개 모두 입력하세요.")
            if len(set(nums)) != 6:
                raise forms.ValidationError("중복 없이 6개를 선택하세요.")
            cleaned["numbers"] = ",".join(str(n) for n in sorted(nums))
        else:
            cleaned["numbers"] = generate_auto_numbers()
        return cleaned
