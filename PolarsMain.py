import polars as pl
import sys
import time
from datetime import datetime

if __name__ == '__main__':
    inTime = datetime.strptime(sys.argv[1] + " " + sys.argv[2], "%Y-%m-%d %H")
    outTime = datetime.strptime(sys.argv[3] + " " + sys.argv[4], "%Y-%m-%d %H")
    if inTime < outTime:
        start = time.perf_counter_ns()
        df = pl.read_csv(
            r"C:\PyCharm\CSC369\Assignment1\2022_place_canvas_history.csv\2022_place_canvas_history.csv"
        )
        df = df.with_columns(
            pl.col("timestamp")
            .str.slice(0, 19)
            .str.to_datetime(
                format="%Y-%m-%d %H:%M:%S"
            )
        )
        timeframe = (df.filter(
                (pl.col("timestamp") >= inTime) &
                (pl.col("timestamp") <= outTime)))
        max_pixel = (timeframe
            .group_by("pixel_color")
            .agg(pl.len().alias("count"))
            .sort("count", descending=True)
            .limit(1)
        )
        max_coord = (timeframe
            .group_by("coordinate")
            .agg(pl.len().alias("count"))
            .sort("count", descending=True)
            .limit(1)
        )
        end = time.perf_counter_ns()
        elapsed_sec = (end - start) / 1000000000
        print("Most Placed Color: " + str(max_pixel))
        print("Most Placed Pixel Location: " + str(max_coord))
        print("Execution Time: " + str(elapsed_sec))
    else:
        print("End hour must be after start hour")
        sys.exit(1)