import warnings
warnings.filterwarnings("ignore", category=SyntaxWarning)

import pandas as pd
import tkinter as tk
import ttkbootstrap as ttk
import sys, os
import warnings
warnings.filterwarnings("ignore", category=SyntaxWarning)



def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS  # temp folder created by PyInstaller
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)


# GUI
window = ttk.Window(themename = 'solar')
window.title("Movie Recommender")

title = ttk.Label(
    master = window,
    text = 'Movie Recommendation System',
    font = 'Calibri 24 bold'
)
title.pack(pady = 20)

warning = ttk.Label(
    master = window,
    text = "Warning: \n Please separate the desired genres by comma if you have multiple.",
    font = 'Calibri 9'
)
warning.pack(pady = 10)

def fetch_recom():
    if selected_op.get() == "OR":
        sorting_or()
    elif selected_op.get() == "AND":
        sorting_and()

# Sorting  (AND OPERATOR) and Output Generation
def sorting_and():
        genres = genre_tkvar.get().split(',')
        n = n_tkvar.get()
        min_rating = min_rating_tkvar.get()
        rate_sorted = final[final["totalrating"] > min_rating]


        filtered = rate_sorted
        for g in genres:
            filtered = filtered[filtered["genres"].str.contains(g.strip(), case = False, na = False)]

        final_reco = filtered.sort_values("rating", ascending = False).head(n)

        output_box.delete("1.0", tk.END)
        output_box.insert(tk.END, final_reco[["title", "rating", "movieId", "genres"]].to_string())

# Sorting  (OR OPERATOR) and Output Generation
def sorting_or():
    genres = genre_tkvar.get().split(',')
    n = n_tkvar.get()
    min_rating = min_rating_tkvar.get()
    rate_sorted = final[final["totalrating"] > min_rating]
    mask = False
    for g in genres:
        mask = mask | rate_sorted["genres"].str.contains(g.strip(), case = False, na = False)

    filtered = rate_sorted[mask]
    final_reco = filtered.sort_values("rating", ascending = False).head(n)
    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, final_reco[["title", "rating", "movieId", "genres"]].to_string())



# Reading data with PANDAS
ratings = pd.read_csv(resource_path("ratings.csv"))
movies = pd.read_csv(resource_path("movies.csv"))

del ratings["timestamp"]

avg_ratings = ratings.groupby("movieId")["rating"].mean().reset_index()
total_ratings = ratings.groupby("movieId")["rating"].count().reset_index()
total_ratings.rename(columns={"rating":"totalrating"}, inplace = True)

merged = pd.merge(avg_ratings, total_ratings, on = "movieId")
final = pd.merge(merged, movies)

# INPUT

input_frame = ttk.Frame(master = window)
genre_tkvar = ttk.StringVar()
min_rating_tkvar = ttk.IntVar()
n_tkvar = ttk.IntVar()
genre_title = ttk.Label(master = input_frame, text = "Genres:")
minratings_title = ttk.Label(master = input_frame, text = "Minimum Ratings Required:")
nmovies_title = ttk.Label(master = input_frame, text = "Number of Movies:")
search_genres = ttk.Entry(master = input_frame, textvariable = genre_tkvar)
search_min_ratings = ttk.Entry(master = input_frame, textvariable = min_rating_tkvar)
search_nmovies = ttk.Entry(master = input_frame, textvariable = n_tkvar)
operator = ttk.Frame(master = window)
selected_op = ttk.StringVar()
selected_op.set("OR")
op = ttk.OptionMenu(operator, selected_op,
                         "OR",
                         "OR",
                         "AND")

op.pack()
operator.pack()
button = ttk.Button(master=input_frame, text="Fetch Recommendations", command=fetch_recom)
genre_title.pack(side = 'left', padx = 30, pady = 30)
search_genres.pack(side = 'left', padx = 30, pady = 30)
minratings_title.pack(side = 'left', padx = 30, pady = 30)
search_min_ratings.pack(side = 'left', padx = 30, pady = 30)
nmovies_title.pack(side = 'left', padx = 30, pady = 30)
search_nmovies.pack(side = 'left', padx = 30, pady = 30)
button.pack(side = 'right', padx = 20, pady = 20)
input_frame.pack()



# Output Label
output_frame = ttk.Frame(master = window)
output_string = tk.StringVar()
output_label = ttk.Label(
    master = output_frame,
    font = 'Calibri 18',
    textvariable = output_string
)
output_box = tk.Text(window, height=20, width=150, font=("Consolas", 10))
output_box.pack(pady=20)
output_label.pack()
output_frame.pack()






# type = input("Type of operator for genre sorting (and/or):")



#CALLING THE FUNCTIONS
#if type.strip().lower() == "and":
 #   sorting_and(*genres, n=n, min_rating=min_rating)
#elif type.strip().lower() == "or":
 #   sorting_or(*genres, n=n, min_rating=min_rating)

#print(f"\n\n If you want a link to watch the movie: \n"
 #     f"https://movielens.org/movies/ (movieId)  <---- input the movieId of the movie you want to watch")
#input("\n Press any button to exit..")

disclaimer = ttk.Label(
    master = window,
    text = "\n\n If you want a link to watch the movie: \n https://movielens.org/movies/ (movieId)  <---- input the movieId of the movie you want to watch",
    font = 'Calibri 14 italic'
)
disclaimer.pack()

window.mainloop()