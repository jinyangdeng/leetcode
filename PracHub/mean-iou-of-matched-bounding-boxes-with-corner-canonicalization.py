"""
Original problem: https://prachub.com/coding-questions/mean-iou-of-matched-bounding-boxes-with-corner-canonicalization
"""
def mean_iou(predicted, ground_truth):
    # 可以 refactor, min/max 很容易弄错
    def normalize(point):
        x1, y1, x2, y2 = point
        return [min(x1, x2), max(x1, x2), min(y1, y2), max(y1, y2)]

    for idx in range(len(predicted)):
        predicted[idx] = normalize(predicted[idx])
    for idx in range(len(ground_truth)):
        ground_truth[idx] = normalize(ground_truth[idx])
    
    def area_of_intersection(point1, point2):
        x_min_1, x_max_1, y_min_1, y_max_1 = point1
        x_min_2, x_max_2, y_min_2, y_max_2 = point2

        # 可以省略掉那些 check，直接用 max(0, ...) 兜底
        x_min = max(x_min_1, x_min_2)
        x_max = min(x_max_1, x_max_2)
        y_min = max(y_min_1, y_min_2)
        y_max = min(y_max_1, y_max_2)
        
        return max(0, y_max - y_min) * max(0, x_max - x_min)
    
    res = []
    for pre, tru in zip(predicted, ground_truth):
        # x_min, x_max, y_min, y_max
        intersection = area_of_intersection(pre, tru)
        if intersection == 0:
            res.append(0)
            continue
        pre_area = abs(pre[1] - pre[0]) * abs(pre[3] - pre[2])
        tru_area = abs(tru[1] - tru[0]) * abs(tru[3] - tru[2])
        res.append(intersection / (pre_area + tru_area - intersection))
    
    return round(sum(res) / len(res), 6)



"""
def mean_iou(predicted, ground_truth):
    for idx in range(len(predicted)):
        x_min = min(predicted[idx][0], predicted[idx][2])
        x_max = max(predicted[idx][0], predicted[idx][2])
        y_min = min(predicted[idx][1], predicted[idx][3])
        y_max = max(predicted[idx][1], predicted[idx][3])
        predicted[idx] = [x_min, x_max, y_min, y_max]
    for idx in range(len(ground_truth)):
        x_min = min(ground_truth[idx][0], ground_truth[idx][2])
        x_max = max(ground_truth[idx][0], ground_truth[idx][2])
        y_min = min(ground_truth[idx][1], ground_truth[idx][3])
        y_max = max(ground_truth[idx][1], ground_truth[idx][3])
        ground_truth[idx] = [x_min, x_max, y_min, y_max]
    
    def area_of_intersection(point1, point2):
        points = list(sorted([point1, point2]))
        point1, point2 = points
        x_min_1, x_max_1, y_min_1, y_max_1 = point1
        x_min_2, x_max_2, y_min_2, y_max_2 = point2

        if not (x_min_1 <= x_min_2 <= x_max_1):
            return 0
        if not ((y_min_1 <= y_min_2 <= y_max_1) or (y_min_1 <= y_max_2 <= y_max_1) or (y_min_2 <= y_min_1 <= y_max_1 <= y_max_2)):
            return 0

        x_min = max(x_min_1, x_min_2)
        x_max = min(x_max_1, x_max_2)
        y_min = max(y_min_1, y_min_2)
        y_max = min(y_max_1, y_max_2)
        
        return (y_max - y_min) * (x_max - x_min)
    
    res = []
    for pre, tru in zip(predicted, ground_truth):
        # x_min, x_max, y_min, y_max
        intersection = area_of_intersection(pre, tru)
        if intersection == 0:
            res.append(0)
            continue
        pre_area = abs(pre[1] - pre[0]) * abs(pre[3] - pre[2])
        tru_area = abs(tru[1] - tru[0]) * abs(tru[3] - tru[2])
        res.append(intersection / (pre_area + tru_area - intersection))
    
    return round(sum(res) / len(res), 6)
"""