from workout import Workout, ChestWorkout, LegsWorkout, BackWorkout, BicepsWorkout, ShoulderWorkout, TricepsWorkout

workouts = [
    ChestWorkout(),
    LegsWorkout(),
    BackWorkout(),
    BicepsWorkout(),
    ShoulderWorkout(),
    TricepsWorkout()
]

for workout in workouts:
    workout.workout()
    print("-" * 30)
