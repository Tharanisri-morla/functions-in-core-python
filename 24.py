def create_html_tag(tag, **attributes):
    print("<", tag, end=" ")

    for key, value in attributes.items():
        print(f"{key}='{value}'", end=" ")

    print(">")


create_html_tag('a', href='https://python.org', target='_blank')