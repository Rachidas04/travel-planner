from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField, DecimalField, DateField
from wtforms.validators import DataRequired, InputRequired, NumberRange, ValidationError

class LoginForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    remember_me = BooleanField('Remember Me')
    submit = SubmitField('Sign In')

class TripPreferenceForm(FlaskForm):
    budget = DecimalField('Budget (€)', validators=[InputRequired(),NumberRange(min=0)])
    start_date = DateField('Start Date', validators=[InputRequired()])
    end_date = DateField('End Date', validators=[InputRequired()])
    submit = SubmitField('Save Preference')
    def validate_end_date(self, field):
        start = self.start_date.data
        end = field.data

        if start is not None and end is not None and end < start:
            raise ValidationError("End date must be on or after the start date.")