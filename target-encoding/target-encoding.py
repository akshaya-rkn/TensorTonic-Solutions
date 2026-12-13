def target_encoding(categories: list, targets: list) -> list:
    """
    Returns each category replaced by its mean target.
    """
    # Write code here
    encoding={}
    for cat,tar in zip(categories,targets):
        if cat not in encoding:
            encoding[cat]=[0,0]
        encoding[cat][0]+=tar
        encoding[cat][1]+=1
    for cat in encoding:
        encoding[cat]=encoding[cat][0]/encoding[cat][1]
    result=[encoding[cat] for cat in categories]
    return result