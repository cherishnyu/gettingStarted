def welcome_assignment_answers(question):


    if question == "In Slack, what is the secret passphrase posted in the #lab-python-getting-started channel posted by a TA?":
        answer = "pcap"

    elif question == "Are encoding and encryption the same? - Yes/No":
        answer = "No"

    elif question == "Is it possible to decrypt a message without a key? - Yes/No":
        answer = "No"

    elif question == "Is it possible to decode a message without a key? - Yes/No":
        answer = "Yes"

    elif question == "Is a hashed message supposed to be un-hashed? - Yes/No":
        answer = "No"

    elif question == "What is the SHA256 hashing value of your NYU email and use the answer in your code - ":
        # SHA256 of cga8081@nyu.edu
        answer = "37b2a42ad68cc276bfbd4c56691c80ee1ec47c24b2b13db7e56459bb4509759d"

    elif question == "Is MD5 a secured hashing algorithm? - Yes/No":
        answer = "No"

    elif question == "What layer of the TCP/IP model does the protocol DNS belong to? - The answer should be an integer number":
        # DNS is an Application layer protocol
        answer = 5

    elif question == "What layer of the TCP/IP model does the protocol ICMP belong to? - The answer should be an integer number":
        # ICMP works at the Network layer
        answer = 3

    else:
        # In case of a typo or unexpected input
        answer = "Question not recognized. Please check for typos."

    return answer