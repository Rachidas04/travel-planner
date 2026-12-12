from flask import render_template
from app import app
import os
import psycopg
from flask import request
from app.forms import TripPreferenceForm


@app.route('/')
@app.route('/index')
def index():
    user = {'name': 'Rachida'}

    destinations = [
        {'name': 'Barcelona', 'interest': 'City and beach'},
        {'name': 'Paris', 'interest': 'Culture and history'},
        {'name': 'London', 'interest': 'Food and sightseeing'}
    ]

    return render_template(
        'index.html',
        title='Home',
        user=user,
        destinations=destinations
    )


@app.route('/about')
def about():
    return render_template('about.html', title='About Us')

@app.route('/budget')
def budget_search():
    budget = request.args.get('budget', type=float)
    results = None

    if budget is not None and budget >= 0:
        with psycopg.connect(
            host=os.environ.get("DB_HOST", "localhost"),
            port=5432,
            dbname="travel_planner",
            user="postgres",
            password=os.environ.get("DB_PASSWORD"),
        ) as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    SELECT destination_name, country, estimated_cost
                    FROM destination
                    WHERE estimated_cost <= %s
                    ORDER BY estimated_cost
                    """,
                    (budget,),
                )
                results = cursor.fetchall()

    return render_template(
        'budget.html',
        title='Search by Budget',
        results=results,
        budget=budget,
    )
@app.route('/destinations')
def destinations():
    with psycopg.connect(
        host=os.environ.get("DB_HOST", "localhost"),
        port=5432,
        dbname="travel_planner",
        user="postgres",
        password=os.environ.get("DB_PASSWORD"),
    ) as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT destination_name, country, estimated_cost, activities
                FROM destination
                ORDER BY destination_name
                """
            )
            destination_list = cursor.fetchall()

    return render_template(
        "destinations.html",
        title="Destinations",
        destinations=destination_list,
    )



@app.route ('/recommendations')
def recommendations():
    
    with psycopg.connect(
        host=os.environ.get("DB_HOST", "localhost"),
        port=5432,
        dbname="travel_planner",
        user="postgres",
        password=os.environ.get("DB_PASSWORD"),
    ) as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT tp.preference_id, tp.budget 
                FROM trip_preference AS tp
                JOIN users AS u ON u.user_id = tp.user_id
                WHERE u.email = 'sample@example.com'
                ORDER BY tp.preference_id DESC
                LIMIT 1;
                """

            )
            saved_trip = cursor.fetchone()

            if saved_trip is None:
                return 'Save a trip preference first.'

            budget = saved_trip[1]
            cursor.execute(
                """
                SELECT destination_name, country, estimated_cost
                FROM destination
                WHERE estimated_cost <= %s
                ORDER BY estimated_cost, destination_name
                """,
                (budget,),
            )
            results = cursor.fetchall()

    return render_template(
        'recommendations.html',
        title='Recommendations',
        budget=budget,
        results=results,
    )

@app.route('/preference', methods=['GET', 'POST'])
def preference():
    form = TripPreferenceForm()

    if form.validate_on_submit():
        with psycopg.connect( host=os.environ.get("DB_HOST", "localhost"),
        port=5432,
        dbname="travel_planner",
        user="postgres",
        password=os.environ.get("DB_PASSWORD")

        ) as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    "SELECT user_id FROM users WHERE email = %s",
                    ("sample@example.com",),
                )
                user = cursor.fetchone()
                if user is None:
                    return 'Demo account is missing.', 500

                start_date = form.start_date.data

                cursor.execute(
                    """
                    INSERT INTO trip_preference
                        (user_id, budget, start_date, end_date, preferred_month)
                    VALUES (%s, %s, %s, %s, %s)
                    """,
                    (
                        user[0],
                        form.budget.data,
                        start_date,
                        form.end_date.data,
                        start_date.month,
                    ),
                )
            
        return 'Trip preference saved'

    return render_template('preference.html', form=form)

