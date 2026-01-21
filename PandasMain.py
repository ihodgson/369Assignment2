import pandas as pd
import sys
import time
from datetime import datetime

if __name__ == '__main__':
    inTime = datetime.strptime(sys.argv[1] + " " + sys.argv[2], "%Y-%m-%d %H")
    outTime = datetime.strptime(sys.argv[3] + " " + sys.argv[4], "%Y-%m-%d %H")
    pixel_count = pd.Series(dtype = int)
    coord_count = pd.Series(dtype = int)
    if inTime < outTime:
        start = time.perf_counter_ns()
        for chunk in pd.read_csv(
                r"C:\PyCharm\CSC369\Assignment1\2022_place_canvas_history.csv\2022_place_canvas_history.csv",
                chunksize=500000
        ):
            timestamp_str = chunk["timestamp"].str.slice(0, 19)
            chunk["timestamp"] = pd.to_datetime(timestamp_str, format="%Y-%m-%d %H:%M:%S", errors='coerce')
            filtered = chunk.loc[((chunk["timestamp"] >= inTime) & (chunk["timestamp"] <= outTime))]
            if not filtered.empty:
                pixel_count = pixel_count.add(filtered["pixel_color"].value_counts(), fill_value = 0)
                coord_count = coord_count.add(filtered["coordinate"].value_counts(), fill_value = 0)

        max_pixel = pixel_count.idxmax()
        max_coord = coord_count.idxmax()
        end = time.perf_counter_ns()
        elapsed_sec = (end - start) / 1000000000
        print("Most Placed Color: " + str(max_pixel))
        print("Most Placed Pixel Location: " + str(max_coord))
        print("Execution Time: " + str(elapsed_sec))
    else:
        print("End hour must be after start hour")
        sys.exit(1)