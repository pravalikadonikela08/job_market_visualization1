
import seaborn as sns
import matplotlib.pyplot as plt

# Apply global theme for good-looking charts
sns.set_theme(
    style="whitegrid",
    palette="Set2",
    font_scale=1.1
)

# 1️⃣ Colorful Bar Chart: Average Salary by Job Role
def salary_by_job(df):
    fig, ax = plt.subplots(figsize=(11, 5))

    sns.barplot(
        x="Job Title",
        y="Salary",
        data=df,
        palette="tab10",   # 🌈 colorful bars
        ax=ax
    )

    ax.set_title("Average Salary by Job Role", fontsize=14, fontweight="bold")
    ax.set_xlabel("Job Role")
    ax.set_ylabel("Salary (INR)")
    plt.xticks(rotation=20)

    return fig


# 2️⃣ Bubble Scatter Plot: Salary vs Experience
def salary_vs_experience(df):
    fig, ax = plt.subplots(figsize=(11, 5))

    sns.scatterplot(
        x="Experience",
        y="Salary",
        hue="Job Title",
        size="Salary",
        sizes=(50, 300),
        alpha=0.8,
        palette="husl",    # 🌈 colorful dots
        data=df,
        ax=ax
    )

    ax.set_title("Salary vs Experience", fontsize=14, fontweight="bold")
    ax.set_xlabel("Experience (Years)")
    ax.set_ylabel("Salary (INR)")
    ax.legend(bbox_to_anchor=(1.05, 1), loc="upper left")

    return fig


# 3️⃣ Colorful Bar Chart: Job Availability by Location
def jobs_by_location(df):
    fig, ax = plt.subplots(figsize=(9, 5))

    location_counts = df["Location"].value_counts()

    sns.barplot(
        x=location_counts.index,
        y=location_counts.values,
        palette="viridis",   # 🌈 gradient colors
        ax=ax
    )

    ax.set_title("Job Availability by Location", fontsize=14, fontweight="bold")
    ax.set_xlabel("Location")
    ax.set_ylabel("Number of Jobs")

    return fig
