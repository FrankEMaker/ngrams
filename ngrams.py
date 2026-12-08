import random

ROMEO_SOLILOQUY = """
        But, soft! what light through yonder window breaks?
        It is the east, and Juliet is the sun.
        Arise, fair sun, and kill the envious moon,
        who is already sick and pale with grief, 
        That thou her maid art far more fair than she:
        be not her maid, since she is envious;
        her vestal livery is but sick and green
        and none but fools do wear it; cast it off.
        It is my lady, O, it is my love! 
        O, that she knew she were!
        She speaks yet she says nothing: what of that?
        Her eye discourses; I will answer it.
        I am too bold, 'tis not to me she speaks:
        two of the fairest stars in all the heaven, 
        having some business, do entreat her eyes
        to twinkle in their spheres till they return.
        What if her eyes were there, they in her head?
        The brightness of her cheek would shame those stars,
        as daylight doth a lamp; her eyes in heaven 
        would through the airy region stream so bright
        that birds would sing and think it were not night.
        See, how she leans her cheek upon her hand!
        O, that I were a glove upon that hand,
        that I might touch that cheek!"""


def compute_ngrams(tokens, n=2):
    
    ngrams_dict = {}
    for i in range (len(tokens) - n + 1):
        #Assigns key to whatever i goes to in token
        key = tokens[i]
        value_tuple = tuple(tokens[i+1 : i+n])
        #Checks to see if it is new
        if key not in ngrams_dict:
            ngrams_dict[key] = []
        #It adds to the key
        ngrams_dict[key].append(value_tuple)
    return ngrams_dict


    



def gen_passage(ngram_dict, length):
    
    if length <= 0:
        return []
    
    #Select a random start token
    current_token = random.choice(sorted(ngram_dict.keys()))
    passage = [current_token]
    
    # Continue until it reaches the count length
    while len(passage) < length:
        #If current token is a key, pick a random tuple from its list
        if current_token in ngram_dict:
            chosen_tuple = random.choice(ngram_dict[current_token])
        else:
            #Otherwise, pick a new random key and append it first
            current_token = random.choice(sorted(ngram_dict.keys()))
            passage.append(current_token)
            chosen_tuple = random.choice(ngram_dict[current_token])
            
        #Append the elements of the chosen tuple to the passage
        for token in chosen_tuple:
            passage.append(token)
            
        #The last token of the tuple is the new current token
        current_token = chosen_tuple[-1]
        
    #Trim the passage if it exceeded the requested token count length
    return " ".join(passage[:length])
