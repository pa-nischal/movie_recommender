# 🎬 Movie Recommendation System (Tkinter + Python)

A desktop-based **Movie Recommendation GUI** built using **Tkinter** and **ttkbootstrap**, powered by **Pandas** and **Matplotlib**.  
It allows users to filter and view top-rated movies by genre and minimum rating, using both **AND** and **OR** logic operators for flexible searching.

---

## ⚙️ Features
- 🧠 **Genre-based recommendations** — choose single or multiple genres.
- 🔢 **AND / OR filtering modes:**
  - **OR:** returns movies matching *any* selected genres.
  - **AND:** returns movies that match *all* selected genres.
- ⭐ **Minimum rating filter** — only shows movies with sufficient number of ratings.
- 🎯 **Top N recommendations** — specify how many movies you want to see.
- 🪄 **Interactive GUI** built with `ttkbootstrap` for modern themes.
- 📊 **Data processing** handled by `pandas` for efficient filtering and sorting.

---

## 🧩 Tech Stack
**Languages & Libraries**
- `Python 3.x`
- `tkinter`, `ttkbootstrap` → GUI
- `pandas`, `numpy` → Data manipulation
- `matplotlib` → Backend (Tk integration, optional visualization)
- `Pillow` → Image handling (optional assets)

**Dataset**
- `movies.csv` and `ratings.csv` (from [MovieLens dataset](https://grouplens.org/datasets/movielens/))

---

## 📂 Project Structure
```
📦 MovieRecommender
 ┣ 📜 main.py
 ┣ 📄 movies.csv
 ┣ 📄 ratings.csv
 ┣ 🖼️ (optional images)
 ┗ 📘 README.md
```

---

## 🚀 How to Run
1. Clone the repo or download the files.
2. Install required dependencies:
   ```bash
   pip install pandas numpy matplotlib pillow ttkbootstrap
   ```
3. Place `movies.csv` and `ratings.csv` in the same folder as `main.py`.
4. Run the app:
   ```bash
   python main.py
   ```
5. Enter:
   - **Genres:** Comma-separated (e.g., `Action, Adventure`)
   - **Minimum Ratings Required:** e.g., `500`
   - **Number of Movies:** e.g., `10`
   - Choose **AND** or **OR** operator
   - Click **Fetch Recommendations**

---

## 🧠 Example Usage
**Input:**
```
Genres: Action, Adventure
Minimum Ratings Required: 500
Number of Movies: 10
Operator: AND
```

**Output:**  
Displays top 10 *Action-Adventure* movies with high ratings.

---

## 🔗 Notes
- To view a movie’s page:
  ```
  https://movielens.org/movies/<movieId>
  ```
- Compatible with **PyInstaller** for converting into an `.exe`:
  ```bash
  pyinstaller --onefile --noconsole main.py
  ```

---

## 📸 Screenshot (Optional)
_Add a screenshot of your GUI here:_
```
![App Screenshot](screenshot.png)
```

---

## 🧑‍💻 Author
**Nischal Pokharel**  
B.Tech in Artificial Intelligence, Kathmandu University  
[GitHub @pa-nischal](https://github.com/pa-nischal) | [Twitter @pa_nischal](https://x.com/pa_nischal)
