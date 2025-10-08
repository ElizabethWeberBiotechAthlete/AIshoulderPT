def get_injury_time():
    """Ask user for the time since injury in hours."""
    try:
        time_since_injury = float(input("Length of time since injury in hours: "))
        return time_since_injury
    except ValueError:
        print("Invalid input, please enter a number.")
        return get_injury_time()  # Retry if invalid input is entered

def get_conditions():
    """Ask user about conditions and return appropriate response."""
    conditions = [
        "Arthritis or chronic muscle tension",
        "Tight or spasming muscles",
        "Before workout"
    ]

    print("Any of the following true? (yes/no):")
    for condition in conditions:
        response = input(f" - {condition}: ").strip().lower()
        if response == "yes":
            return "heat"  # Heat is the result if any condition is true

    return "ice"  # Ice is the result if none of the conditions are true

def main():
    time_since_injury = get_injury_time()

    if time_since_injury < 48:
        treatment = "ice"
    else:
        treatment = get_conditions()

    print(f"Treatment: {treatment}")
    print("Wrap in a cloth and use for 15-20 minutes on affected area.")

# Run the program
main()

def get_injury_type():
    """Ask user to select an injury type (1, 2, or 3)."""
    print("Please select the type of injury:")
    print("1. Tight or shortened muscles, decreased flexibility, or just completed a workout")
    print("2. Muscle pain, muscle knots, or a specific area of discomfort")
    print("3. Stiffness")

    try:
        injury_type = int(input("Enter 1, 2, or 3: "))
        if injury_type not in [1, 2, 3]:
            print("Invalid selection. Please enter 1, 2, or 3.")
            return get_injury_type()  # Retry if invalid input
        return injury_type
    except ValueError:
        print("Invalid input. Please enter a number (1, 2, or 3).")
        return get_injury_type()  # Retry if non-numeric input is entered

def provide_treatment(injury_type):
    """Provide treatment based on the injury type selected by the user."""
    if injury_type == 1:
        return "Try stretching."
    elif injury_type == 2:
        return "Try pressure point/foam rolling."
    elif injury_type == 3:
        return "Try light activity: walking, swimming, or yoga"

def main():
    injury_type = get_injury_type()  # Get injury type from user
    treatment = provide_treatment(injury_type)  # Get corresponding treatment
    print(f"Recommendation: {treatment}")  # Display treatment recommendation

# Run the program
main()

# Global set to keep track of all the muscles already used
used_muscles = set()

# Function to ask user about soreness/pain and return the corresponding muscles
def ask_soreness_location():
    print("Where is your soreness/pain?")
    print("Options: Shoulder, Arm, Neck, Trunk, Spine")
    locations = input("Enter location(s) (comma separated): ").strip().lower().split(',')

    # Clean the input locations by stripping any extra spaces
    return [location.strip() for location in locations]


# Function to handle the shoulder input and suggest muscles
def handle_shoulder():
    print("\nWhat movement is uncomfortable?")
    print("Options: flexion, abduction, extension, instability")
    movements = input("Enter movement(s) (comma separated): ").strip().lower().split(',')

    muscles = set()
    for movement in movements:
        movement = movement.strip()
        if movement == "flexion":
            muscles.update(['deltoid', 'coracobrachialis'])
        elif movement == "abduction":
            muscles.update(['deltoid'])
        elif movement == "extension":
            muscles.update(['deltoid'])
        elif movement == "instability":
            muscles.update(['supraspinatus', 'infraspinatus', 'teres minor', 'subscapularis', 'coracobrachialis'])

    # Remove muscles already used in other locations
    muscles.difference_update(used_muscles)
    used_muscles.update(muscles)

    return list(muscles)

# Function to handle the arm input and suggest muscles
def handle_arm():
    print("\nWhat movement is uncomfortable?")
    print("Options: arm abduction, lateral rotation of arm, medial rotation of the arm, adduction, extension, flexion of elbow, supination of forearm, scapula elevation, upward rotation of scapula, downward rotation of scapula, scapula retraction, scapula depression, scapula protraction, scapula stabilization")
    movements = input("Enter movement(s) (comma separated): ").strip().lower().split(',')

    muscles = set()
    for movement in movements:
        movement = movement.strip()
        if movement == "arm abduction":
            muscles.update(['supraspinatus'])
        elif movement == "lateral rotation of arm":
            muscles.update(['infraspinatus', 'teres minor'])
        elif movement == "medial rotation of the arm":
            muscles.update(['subscapularis', 'teres major', 'latissimus dorsi'])
        elif movement == "adduction":
            muscles.update(['teres major', 'coracobrachialis', 'latissimus dorsi'])
        elif movement == "extension":
            muscles.update(['teres major', 'latissimus dorsi'])
        elif movement == "flexion of elbow":
            muscles.update(['bicep', 'biceps brachii', 'brachialis'])
        elif movement == "supination of forearm":
            muscles.update(['bicep', 'biceps brachii'])
        elif movement == "scapula elevation":
            muscles.update(['upper trapezius', 'levator scapulae'])
        elif movement == "upward rotation of scapula":
            muscles.update(['upper trapezius', 'lower trapezius', 'serratus anterior'])
        elif movement == "downward rotation of scapula":
            muscles.update(['levator scapulae', 'rhomboids'])
        elif movement == "scapula retraction":
            muscles.update(['middle trapezius', 'rhomboids'])
        elif movement == "scapula depression":
            muscles.update(['lower trapezius'])
        elif movement == "scapula protraction":
            muscles.update(['serratus anterior'])
        elif movement == "scapula stabilization":
            muscles.update(['serratus anterior', 'rhomboids'])

    # Remove muscles already used in other locations
    muscles.difference_update(used_muscles)
    used_muscles.update(muscles)

    return list(muscles)


# Function to handle neck input and suggest muscles
def handle_neck():
    print("\nWhat movement is uncomfortable?")
    print("Options: head rotation, neck flexion, lateral flexion neck, extension neck")
    movements = input("Enter movement(s) (comma separated): ").strip().lower().split(',')

    muscles = set()
    for movement in movements:
        movement = movement.strip()
        if movement == "head rotation":
            muscles.update(['sternocleidomastoid', 'splenius capitis'])
        elif movement == "neck flexion":
            muscles.update(['sternocleidomastoid', 'scalenes'])
        elif movement == "lateral flexion neck":
            muscles.update(['sternocleidomastoid', 'levator scapulae', 'splenius capitis', 'scalenes', 'longissimus'])
        elif movement == "extension neck":
            muscles.update(['levator scapulae', 'splenius capitis', 'upper trapezius', 'longissimus'])

    # Remove muscles already used in other locations
    muscles.difference_update(used_muscles)
    used_muscles.update(muscles)

    return list(muscles)


# Function to handle trunk input and suggest muscles
def handle_trunk():
    print("\nWhat movement is uncomfortable?")
    print("Options: trunk rotation, lateral flexion of trunk, trunk flexion")
    movements = input("Enter movement(s) (comma separated): ").strip().lower().split(',')

    muscles = set()
    for movement in movements:
        movement = movement.strip()
        if movement == "trunk rotation":
            muscles.update(['external oblique', 'internal oblique'])
        elif movement == "lateral flexion of trunk":
            muscles.update(['external oblique', 'internal oblique'])
        elif movement == "trunk flexion":
            muscles.update(['external oblique', 'internal oblique'])

    # Remove muscles already used in other locations
    muscles.difference_update(used_muscles)
    used_muscles.update(muscles)

    return list(muscles)


# Function to handle spine input and suggest muscles
def handle_spine():
    print("\nWhat movement is uncomfortable?")
    print("Options: vertebral column extension, vertebral column lateral flexion")
    movements = input("Enter movement(s) (comma separated): ").strip().lower().split(',')

    muscles = set()
    for movement in movements:
        movement = movement.strip()
        if movement == "vertebral column extension":
            muscles.update(['iliocostalis', 'longissimus', 'spinalis'])
        elif movement == "vertebral column lateral flexion":
            muscles.update(['iliocostalis', 'longissimus'])

    # Remove muscles already used in other locations
    muscles.difference_update(used_muscles)
    used_muscles.update(muscles)

    return list(muscles)


# Function to store the results in a file
def store_results(results):
    with open("shoulder_therapy_results.txt", "w") as file:
        for location, muscles in results.items():
            file.write(f"{location.capitalize()} muscles:\n")
            for muscle in muscles:
                file.write(f"  - {muscle}\n")
            file.write("\n")


# Main function to coordinate the program flow
def main():
    results = {}

    # Get the soreness locations (allowing multiple inputs)
    locations = ask_soreness_location()

    # Process each location
    for location in locations:
        if location == "shoulder":
            results['shoulder'] = handle_shoulder()
        elif location == "arm":
            results['arm'] = handle_arm()
        elif location == "neck":
            results['neck'] = handle_neck()
        elif location == "trunk":
            results['trunk'] = handle_trunk()
        elif location == "spine":
            results['spine'] = handle_spine()
        else:
            print(f"\nInvalid input for location: {location.capitalize()}. Skipping this entry.")

    # Store the results in a file
    store_results(results)
    print("\nResults have been saved to 'shoulder_therapy_results.txt'.")


if __name__ == "__main__":
    main()

# List of stretches or exercises corresponding to specific muscles
exercise_dict = {
    "deltoid": [
        "Arm circles: Stand up straight with your arms by sides, lift arm overhead, back, then back down 15 reps",
        "Back slaps: Hug yourself, then swing your arms behind you and hug yourself",
        "Reverse shoulder stretch: Stand up and reach behind you bringing both hands together",
        "Doorway shoulder stretch*: Stand inside a doorway with your arm at 90 degrees palm facing towards the wall, lean forward and away till you feel a stretch, hold for 30 seconds, relax. Now bring your arm to 120 degrees and hold for 30 seconds, then to 45 degrees and hold for 30 seconds. Repeat on other side.",
        "Cross body stretch (rear): Reach your arm across your body and hold for 30 seconds, repeat on other side"
    ],
    "supraspinatus": [
        "Front support: 3 x 30 seconds - Get into quadruped position, press hands and toes to lift knees slightly off the ground, hover knees and hold 30 seconds, reset",
        "Double shoulder stretch: 3x30 seconds, stand in with hands on waist, press elbows forward until you feel a stretch, hold for 30 seconds"
    ],
    "infraspinatus": [
        "Sleepers stretch: Lie on your side, with your arm at 90 degrees, use your other hand to push forearm towards the floor, hold for 30 seconds, repeat on other side",
        "Child's pose: Get into baby position and move your arms across your body until you feel a stretch, hold for 30 seconds, then reset and repeat on other side"
    ],
    "teres minor": [
        "Sleepers stretch (same as infraspinatus)",
        "Cross body stretch (same as infraspinatus)",
        "Standing wall stretch: Stand facing a wall, place elbows on a wall above your head, lean forward until you feel a stretch, hold for 30 seconds, repeat 3 times",
        "Wall stretch: Stand sideways next to a wall, place arm behind your back and on a wall, push gently your arm backward with your body, pushing your shoulder into internal rotation, hold for 30 seconds"
    ],
    "subscapularis": [
        "Doorway shoulder stretch (same as deltoid)"
    ],
    "teres major": [
        "Overhead Lat Stretch"
    ],
    "biceps brachii": [
        "Standing bicep stretch"
    ],
    "brachialis": [
        "Brachialis stretch: Stand or sit up straight with your arm extended straight out in front of you, palm facing down. Bend your wrist so that your fingers point downward. Use your opposite hand to gently pull your fingers towards your body, increasing the stretch along your forearm and upper arm. Hold for 15-30 seconds. Switch arms and repeat."
    ],
    "coracobrachialis": [
        "Coracobrachialis stretch: Stand next to a doorway or wall. Extend your arm to the side at shoulder height and place your palm against the doorway or wall. Rotate your body away from the extended arm to create a stretch in the front of your shoulder and upper arm. Hold for 15-30 seconds. Repeat on other side."
    ],
    "sternocleidomastoid": [
        "Sternocleidomastoid, upper trapezius stretch"
    ],
    "upper trapezius": [
        "Upper trapezius stretch, levator scapulae stretch, Splenius Capitis, Sternocleidomastoid, upper trap"
    ],
    "middle trapezius": [
        "Middle trapezius stretch: Cross your arms in front of you, grab the opposite elbows with each hand, gently round your back and pull your arms away from your body to stretch the middle of your back."
    ],
    "scalenes": [
        "Scalenes stretch: To stretch the neck flexors and laterally flex the neck."
    ],
    "internal oblique": [
        "Internal & external oblique stretch: Stand with feet shoulder-width apart. Reach one arm overhead while keeping the other hand on your hip. Lean your torso to the opposite side of the raised arm, reaching your arm over your head."
    ],
    "iliocostalis": [
        "Side bend stretch: Reach to the side to stretch the iliocostalis muscle."
    ],
    "longissimus": [
        "Seated forward bend: This stretch targets the longissimus muscle."
    ],
    "spinalis": [
        "Cat-cow stretch: This dynamic movement stretches the spinalis muscle."
    ]
}

# Function to read the content of the file and suggest exercises/stretching
def suggest_exercises_from_file(filename="shoulder_therapy_results.txt"):
    try:
        with open(filename, "r") as file:
            content = file.read().lower()  # Read and convert all content to lowercase
    except FileNotFoundError:
        print(f"The file {filename} does not exist.")
        return

    # Set to store muscles that have already triggered an exercise suggestion
    muscles_found = set()
    suggestions = []

    # Loop through each key in the exercise_dict and check if the muscle is mentioned in the file content
    for muscle, exercises in exercise_dict.items():
        if muscle in content and muscle not in muscles_found:
            muscles_found.add(muscle)
            suggestions.append(f"Exercises/Stretching for {muscle.capitalize()}:")
            for exercise in exercises:
                suggestions.append(f"  - {exercise}")
            suggestions.append("")  # Add a blank line after each muscle's suggestions

    # Print the results (or you could save them to another file)
    if suggestions:
        print("\n".join(suggestions))
    else:
        print("No muscles found in the file that have corresponding exercises or stretches.")

# Call the function to suggest exercises based on file content
suggest_exercises_from_file()

