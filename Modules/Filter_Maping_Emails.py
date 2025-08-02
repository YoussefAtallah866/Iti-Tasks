def fm_emails(emails):
    filtered_emails=list(filter(lambda x:"@" in x and "." in  x and x.index("@")<x.index(".") ,emails))
    print(filtered_emails)

    domains =list(map(lambda kk:kk.split("@")[1],filtered_emails))
    print(domains)