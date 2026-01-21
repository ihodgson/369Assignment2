import duckdb
import sys
import time
from datetime import datetime

if __name__ == '__main__':
    inTime = datetime.strptime(sys.argv[1] + " " + sys.argv[2], "%Y-%m-%d %H")
    outTime = datetime.strptime(sys.argv[3] + " " + sys.argv[4], "%Y-%m-%d %H")
    if inTime < outTime:
        start = time.perf_counter_ns()
        df = duckdb.read_csv(
            r"C:\PyCharm\CSC369\Assignment1\2022_place_canvas_history.csv\2022_place_canvas_history.csv",
            auto_detect=True
        )
        timeframe = duckdb.sql("""
            SELECT *
            FROM df
            WHERE timestamp BETWEEN ? AND ?
        """, params=[inTime, outTime])

        max_pixel = duckdb.sql("""
                    SELECT pixel_color, COUNT(*) as count
                    FROM timeframe
                    GROUP BY pixel_color
                    ORDER BY count DESC
                    LIMIT 1
                """)
        max_coord = duckdb.sql("""
                    SELECT coordinate, COUNT(*) AS count
                    FROM timeframe
                    GROUP BY coordinate
                    ORDER BY count DESC
                    LIMIT 1
                """)

        end = time.perf_counter_ns()
        elapsed_sec = (end - start) / 1000000000
        print("Most Placed Color: " + str(max_pixel))
        print("Most Placed Pixel Location: " + str(max_coord))
        print("Execution Time: " + str(elapsed_sec))
    else:
        print("End hour must be after start hour")
        sys.exit(1)