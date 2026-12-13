"""
Created on Sun Dec 13 02:53:37 2026

@author: ISMAIL Houssein , TEGON Gael
"""

import matplotlib.pyplot as plt
from math import log10

# Ask the user which file to choose from the input/ folder
data_weight = input("Enter the CSV file name in input/ (for exemple data_small.csv): ")
INPUT_PATH = "input/" + data_weight

# output files paths
FECAL_IMAGE_PATH = "images/fecal_live_bacteria.png"
CAECUM_IMAGE_PATH = "images/cecal_live_bacteria.png"
ILEUM_IMAGE_PATH = "images/ileal_live_bacteria.png"
FECAL_CSV_PATH = "output/fecal_data.csv"
CAECUM_CSV_PATH = "output/cecal_data.csv"
ILEUM_CSV_PATH = "output/ileal_data.csv"

# Same colors in every graph: red = antibiotic, blue = placebo
ABX_COLOR = 'red'
PLACEBO_COLOR = 'blue'


# Functions

def compute_daily_stats(days, treatments, counts, wanted_treatment, first_day, last_day):
    """Compute, for each day, the mean, min and max of log10(counts)
    for one treatment. Days without any measure are skipped.
    Returns a list: [days_with_data, means, mins, maxs]."""
    days_with_data = []
    means = []
    mins = []
    maxs = []

    for current_day in range(first_day, last_day + 1):
        # log10 of every count measured this day for this treatment
        log_values = []
        for i in range(len(days)):
            if days[i] == current_day and treatments[i].lower() == wanted_treatment:
                log_values.append(log10(counts[i]))

        if len(log_values) > 0:
            total = 0
            lowest = log_values[0]
            highest = log_values[0]
            for value in log_values:
                total = total + value
                if value < lowest:
                    lowest = value
                if value > highest:
                    highest = value
            days_with_data.append(current_day)
            means.append(total / len(log_values))
            mins.append(lowest)
            maxs.append(highest)

    return [days_with_data, means, mins, maxs]


def get_log_counts(treatments, counts, wanted_treatment):
    """Return the list of log10(counts) of the lines of one treatment."""
    log_counts = []
    for i in range(len(treatments)):
        if treatments[i].lower() == wanted_treatment:
            log_counts.append(log10(counts[i]))
    return log_counts


def draw_points(axes, values, position, color, label):
    """Draw every sample as a point next to its box.
    The points are slightly shifted on the x axis so they do not overlap."""
    x_positions = []
    for i in range(len(values)):
        x_positions.append(position + ((i % 5) - 2) * 0.04)
    axes.scatter(x_positions, values, color=color, alpha=0.4, s=50, label=label)


def draw_box_graph(title, placebo_values, abx_values, image_path):
    """Create a box plot (placebo on the left, antibiotic on the right)
    with every sample drawn on top, and save it in an image."""
    figure, axes = plt.subplots()

    boxes = axes.boxplot([placebo_values, abx_values], positions=[1, 2], patch_artist=True)
    # Color each box with the color of its group
    boxes['boxes'][0].set_facecolor(PLACEBO_COLOR)
    boxes['boxes'][0].set_alpha(0.25)
    boxes['boxes'][1].set_facecolor(ABX_COLOR)
    boxes['boxes'][1].set_alpha(0.25)
    # Median lines in dark grey so they do not look like a group color
    for median in boxes['medians']:
        median.set_color('dimgray')

    draw_points(axes, placebo_values, 1, PLACEBO_COLOR, 'Placebo')
    draw_points(axes, abx_values, 2, ABX_COLOR, 'ABX')

    axes.set_xticks([1, 2])
    axes.set_xticklabels(['Placebo', 'ABX'])
    axes.set_title(title, fontsize=14)
    axes.set_xlabel('Treatment', fontsize=12)
    axes.set_ylabel('log10(live bacteria/wet g)', fontsize=12)
    axes.grid(True, linestyle='--')
    figure.legend(loc='right')
    figure.savefig(image_path, dpi=300)


def write_fecal_csv(path, mouse_ids, treatments, days, counts):
    """Write the filtered fecal data: one line per measure."""
    out_file = open(path, 'w')
    out_file.write("mouse_ID;treatment;experimental_day;counts_live_bacteria_per_wet_g\n")
    for i in range(len(counts)):
        out_file.write(';'.join([mouse_ids[i], treatments[i], str(days[i]), str(counts[i])]) + "\n")
    out_file.close()


def write_organ_csv(path, treatments, counts):
    """Write the filtered caecum or ileum data: treatment and count only."""
    out_file = open(path, 'w')
    out_file.write("treatment;counts_live_bacteria_per_wet_g\n")
    for i in range(len(counts)):
        out_file.write(';'.join([treatments[i], str(counts[i])]) + "\n")
    out_file.close()


#read the CSV file

# Fecal data : one value per line in each list
fecal_mouse_ids = []
fecal_treatments = []
fecal_days = []
fecal_counts = []

# Caecum and ileum data for day 0 only: treatment and count
caecum_treatments = []
caecum_counts = []
ileum_treatments = []
ileum_counts = []

file = open(INPUT_PATH, 'r')
line = file.readline()   # skip the header line 
line = file.readline()   # first data line

while line != '':
    clean_line = line.replace('\n', '')   # remove the end-of-line character
    if clean_line != '':                  # ignore empty lines
        columns = clean_line.split(';')   # one item per CSV column

        mouse_id = columns[1]
        treatment = columns[2]
        day = int(columns[5])
        site = columns[8].lower()
        count = float(columns[9])

        if site == 'colon':
            fecal_mouse_ids.append(mouse_id)
            fecal_treatments.append(treatment)
            fecal_days.append(day)
            fecal_counts.append(count)
        elif site == 'caecum' and day == 0:
            caecum_treatments.append(treatment)
            caecum_counts.append(count)
        elif site == 'ileum' and day == 0:
            ileum_treatments.append(treatment)
            ileum_counts.append(count)

    line = file.readline()   # go to the next line
file.close()


# fecal graph 

# First and last day of the experiment that works for every number of days
first_day = fecal_days[0]
last_day = fecal_days[0]
for day in fecal_days:
    if day < first_day:
        first_day = day
    if day > last_day:
        last_day = day

abx_stats = compute_daily_stats(fecal_days, fecal_treatments, fecal_counts,
                                'antibiotic', first_day, last_day)
placebo_stats = compute_daily_stats(fecal_days, fecal_treatments, fecal_counts,
                                    'placebo', first_day, last_day)

fecal_figure, fecal_axes = plt.subplots()

# Antibiotic group: colored area between min and max, dashed line for the mean
fecal_axes.fill_between(abx_stats[0], abx_stats[2], abx_stats[3],
                        color=ABX_COLOR, alpha=0.2)
fecal_axes.plot(abx_stats[0], abx_stats[1], color=ABX_COLOR,
                linestyle='--', linewidth=1, label='Antibiotic')

# Placebo group
fecal_axes.fill_between(placebo_stats[0], placebo_stats[2], placebo_stats[3],
                        color=PLACEBO_COLOR, alpha=0.2)
fecal_axes.plot(placebo_stats[0], placebo_stats[1], color=PLACEBO_COLOR,
                linestyle='--', linewidth=1, label='Placebo')

fecal_axes.set_title('Fecal live bacteria', fontsize=14)
fecal_axes.set_xlabel('Washout day', fontsize=12)
fecal_axes.set_ylabel('log10(live bacteria/wet g)', fontsize=12)
fecal_axes.grid(True, linestyle='--')
fecal_figure.legend(loc='right')
fecal_figure.savefig(FECAL_IMAGE_PATH, dpi=300)


# box plots for the caecum and the ileum

draw_box_graph('Cecal live bacteria',
               get_log_counts(caecum_treatments, caecum_counts, 'placebo'),
               get_log_counts(caecum_treatments, caecum_counts, 'antibiotic'),
               CAECUM_IMAGE_PATH)

draw_box_graph('Ileal live bacteria',
               get_log_counts(ileum_treatments, ileum_counts, 'placebo'),
               get_log_counts(ileum_treatments, ileum_counts, 'antibiotic'),
               ILEUM_IMAGE_PATH)


# filtered data files 

write_fecal_csv(FECAL_CSV_PATH, fecal_mouse_ids, fecal_treatments, fecal_days, fecal_counts)
write_organ_csv(CAECUM_CSV_PATH, caecum_treatments, caecum_counts)
write_organ_csv(ILEUM_CSV_PATH, ileum_treatments, ileum_counts)

print("Done: 3 images in images/ and 3 CSV files in output/")