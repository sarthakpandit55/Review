# student activity analysis :assignment,live class,logged_in = {"Geeta", "Rahul", "Amit", "Sneha", "Kiran"}
# assignments = {"Amit", "Sneha", "Geeta"}
# live_sessions = {"Geeta", "Rahul", "Sneha"} find if student more active in the performance

logged_in = {"Geeta", "Rahul", "Amit", "Sneha", "Kiran"}
assignments = {"Amit", "Sneha", "Geeta"}
live_sessions = {"Geeta", "Rahul", "Sneha"}

count = {"Rahul": 0 , "Geeta" : 0, "Sneha" : 0, "Amit" : 0, "kiran":0}

for i in logged_in:
    if i in assignments:
        count[i] += 1

for i in logged_in:
    if i in live_sessions:
        count[i] += 1

print(count)


