from ehrql import show
from ehrql.tables.core import patients, practice_registrations, clinical_events, medications

index_date = '2024-03-31'

age_17_or_older = patients.age_on(index_date) >= 17
is_alive = patients.is_alive_on(index_date)
# patients.date_of_death.is_null () 
# | patients.date_of_death > index_date

# show(practice_registrations)
# show(practice_registrations.start_date >= index_date)

show(patients)
# show( age_17_or_older, is_alive, age_17_or_older & is_alive)