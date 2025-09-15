# helpers.py
def humanizer(label, size=17):
    label = label.replace("_", " ")
    w = [("Area", "A"), ("Power", "P"), ("Latency", "L")]
    for word, new_word in w:
        label = label.replace(word, new_word)
    
    new_label = ""
    for i in range(len(label)):
        if i < len(label) - 1 and label[i-1].isupper() and label[i + 1].isupper() and label[i] == " ":
            continue
        new_label += label[i]
    
    label = ""
    if "(" in new_label and ")" in new_label:
        p = new_label.index("(")
        fill = size - p
        label = new_label[:p] + new_label[p:].rjust(size + fill, " ")
    else:
        label = new_label.rjust(size + 1, " ")
    
    label.replace(".csv", "")
    
    return label


if __name__ == "__main__":
    print(humanizer("power ALP(10)"))
