"""
D: '26 11 9
A: inco5326 & Gemini 
P: game (play without sticky keys' shortcut)
for "KyS" project ｗａｒｎｉｎｇｓ，, see the read me.
"""

""" Dev Notes
# 【wait doesn't this project violate itchio terms? itch.io/docs/creators/faq#is-adult-content-allowed】
 - what do you mean? there's nothing lewd here. and besides it's for 18 plus only. 
  - make sure you slap a giant 18+ label where everyone can see it. 
  -【you know how it goes...all pedophiles are philosophers. 
     you keep thinking like that, you'll be arguing in discord over MAPS and "normal sexual orientation" and all that. and then groom kids. 】
     - yeah yeah i don't care. Haven't you heard of the saying, "pedophiles do self-sabotage the best?"
        & also apply the horror label. seems fitting. so a horror visual novel.



What the linear VN needs to do:
- the shift (and shift + shift) event:  
 - so when you click shift, it has to cycle through the different voices, updating the dialogue live. 
 - how to code it: 
  - make it so that every time shift is fired, it updates the voiceIndex by "one with a modulus modifier", then 
    using variables, <make sure the next line is the appropriate line> and <advance to the next line>. (the appropriate one.)
  (so for voices 3 and 4, should it be that they are ONLY toggled on and off via double shift? 
  that way you cycle between only 2 voices at a time, not 4. easier to read? or double shift just cycles backwards.)


- note: repurpose ESC (and ESC + E + S + C) and MouseRightButton to do the same thing shift does. 

Devlogs
'26 11 10 7:25
- removed voice2, in favour of using images (maybe danmu too?) to show it alongside voice1.
"""

# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

# define p = Character("Girl") 
# define p2 = Character("Girl2")


init python:
    import random # （shuffle lists)

    # global pause values for dialogue.
    pau1 = 2 
    pau2 = 6
    pau3 = 5 

    mydict = {}



    # Dialogue (voices: Voice1(Girl), Voice3(OverSaturate), Voice4(AdultGirl))
    dialogueGirl = {}
    dialogueGirl_devlist = [ #all dialogue written in order, here. store it all in a list first, then use a for loop to shove them it all into a dictionary. (see previous line.)
        "Alright——3:00pm——time to study. ", #0
        "Math homework must be completed. It must be. ",
        pau1, #2
        "Grade ten review sheet. I already learned all of these!",
        "Heh. Not every tenth grader takes MCR3U1 Grade 11 functions in the tenth grade. Just me.",
        "That makes quite a difference. Slowly but surely...",
        "...Surely. Shirley. Slowly but surely I will become Shirley. ", 
        "Slowly, but, Shirely. Shirely, Slowly. Become. Surely.",
        ".............................................If I work hard enough, it is impossible to fail. ",
        pau2, #line9
        "...ugh.....it's been five hours, and i'm still stuck on question four.",
        "[sigh...] i had to skip like every other question other than five just to get to four. ",
        "& i prollyy got question one WRONG too——",
        "& it's the review questions for grade ten too——", #13
        "If you can't even do the homework questions, how are you supposed to pass the test? the GRADE ELEVEN course without the GRADE TEN review?",
        "shuttup ky.", #line15
        "Now. Which of these review questions can I skip? They're review questions, so like, I can do all of 'em already.", 
        "Well, most of them. I can do most of them already. So, I already know how to simplify functions——or i mean,",
        "irememberenough i mean——i can do it——i'll skip it....pythagorean theorem, uh, i have bigger fish to fry, finding theta...",
        "vert——convert——vertex form convert to vertex form from——given a quadratic, convert to vertex form. Function...",
        "Can't do that question right now. Focus. ", #20
        "It's ok. It's ok 'cause this is just a review test, it's not getting marked for my grade.",
        "i just have to work harder. I just need to keep studying. Then it'll get better.",
        ".....yeah......hey, the school building was HUGE, what the heck——also——like a museum or something——",
        "....",
        "....",
        "......",
        "...",
        "....",
        "....",
        "...。。",
        "。。。。。",
        "。。．．............",
        ".........................................",
        ".......................................................................................................",
        "....Dang, FIVE HOURS has passed! Nice, Ky! and I didn't even start playing games even though I wanted to the whole time!",
        "feeling elite yet? not bad.",
        "now get back to work.",
        ".........",
        ".....what did teacher say?",
        "'I do not tolerate tantrums on academic forums.' ooh, that's gonna be.....",
        pau3, #line 42.
        "but, i tried so hard. ",
        "but i spent all this time reading rereading and writing and staring stupidly at math questions and just wanting to go play games instead but never caved in.",
        "and it's still not done. It's 11:48.",
        "PM.",
        "it's too late. if i don't sleep now i won't frikken wake up tommorrow. Shirley wakes up early. i have to--",
        "whatever she does, you do it.",
        " "
    ]

    for i in range(0, len(dialogueGirl_devlist), 1): # Girl's list-to-dictionary dialogue shover.
        dialogueGirl[i] = dialogueGirl_devlist[i]

        # when you need to modify dialogue, 
        # copy and paste each set into it's own rpy file to use the VScode's built in line indexing.


    
    dialogueVoice3 = {}
    dialogueVoice3_devlist = [ 
        "He abused over 200 children. Death penalty without hesitation. Why didn't it happen, then?",
        "the lowest of the low, often brutally murdered.",
        "“Predators are humans too!” XD XD XD XD XD XD XD XD XD",
        "maffmaticks bucket of tears",
        "i fucking hate these people. Yes. they fucking hate me. ",
        "horrible people in the community",
        "I hate these fuckers so much.", 
        "“Piece of shit pedophile.” That’s right. That’s me. ",
        "When you think about it, ending their pathetic lives in this way is the way to go. ",
        "Ｔｈｅｒｅ　ｉｓ　ａｎ　ｅａｓｙ　ｓｏｌｕｔｉｏｎ　ｔｏ　ｔｈｉｓ．　Ｄｏｎ＇ｔ　SA or abuse anyone。　Don't SA or abuse anyone. It’s easy. Very easy. Easy, easy. But what do you do? reject and crash out. ",
        "Lovely bedtime tales. These stories help me sleep at night. ",
        "the crimes towards the defenseless. How heinous the crimes are towards the defenseless. How henious the crimes are towards the defenseless. ",
        "If we just sentence all pedos to death you won't have to worry about them ever re-offending.",
        "when will you understand that you aren’t a part of humanity?",
        "They learn how the children they harmed felt.",
        "You don’t do stuff like that. You don’t hurt women nor children. Demon.",
        ".", 
        "It will always matter. Always, always, always. even after 5 years, 10, 600, 120 000 000 You will never be ",
        "and you did it yourself. You were warned, advised, recommended, arrested, told, chastised, commanded, but you didn’t listen. you chose to be the demon. You make yourself suffer, because you choose to do so.",
        "Well, all pedophiles are philosophers after all! they really are.",
        "One plus one is five hundred million. ",
        "you chose it. you chose it. you chose it. A predator died in jail and nothing was lost. A predator died in jail and nothing was lost. ",
        "You cannot play victim because you are not victim. ",
        "How many children did you groom, Ky?",
        "...At night all you can hear is him screaming. He kills himself after to end it.",
        "The fact pedos don't get the death sentence pisses me off",
        "“They didn’t have to harm children. It wasn’t necessary for their survival. It was about power, not desire. And that’s why I don’t feel sorry for them.”",
        "Then the supreme classifier has spoken.",
        "It is done. The (s)SC has spoken. ",
        "Ky doesn't matter one bit; the SC triumphs.",
        "Why don’t you understand? Brutally killing pedophiles is good. Why don’t you understand? it saves taxpayers money, too.",
        "Burned to a crisp, head exploded, stabbed 81 times--inmates doing community service. Lovely. ",
        "because they just look like they’re defending child predators. Because you’re just defending child predators. You’re defending child predators.",
        "sex, sex, all you know is sex.",
        "I hate these fuckers so much.",
        "How many children did you exploit, Ky?",
        "They learn how the children they harmed felt.",
        "ｕｕａＡＡＨＨ！！！！ｙｏｕｒＰＲＯＰＯＳＩＴＩＯＮＳａｒｅＴＯＯＰＯＷＥＲＦＵＬ！！！！！！！",
        "you 100％ chose to commit such disgusting acts. Justice is finally being served. Into the hands you go! ",
        "..",
        "..............................................",
        "In the Canadian system they are placed together away from other criminals.",
        ".........",
        "Have you severed any heads recently?",
        "He walks around freely and still protected. If I get a chance I'd take care of it... I wish.",
        "propositionspropositionspropositions,decisions,decisions--",
        "It is insane that the death penalty isn’t given to child rapists. ",
        "Shirely Shuang, ",
        "Kyora Su. ",
        ## Dialogue 4 （FOUR） unused version.
        # "...",
        # "...ha ha.",
        # pau1,
        # "...",
        # "shut the fuck up. ",
        # "...",
        # "so you're braindead & she's smart AF. make it make sense.",
        # "oh my god SHUT UP",
        # "can you just chill for a sec? math isn't this deep, nor that hard.",
        # pau2, ##ＭＡＲＫＥＲ
        # ".....",
        # "....",
        # ".....",
        # "..",
        # "[sigh], still whining.",
        # ".......",
        # "skip all of 'em. not like it'd make a difference.", 
        # "....",
        # "..",
        # "..",
        # "..",
        # "You're not acting like Shirely~~",
        # "lame....ass..wannabe.",
        # "...and retarded, too--dang, such dedication.",
        # "it's 8:00pm.",
        # "...",
        # ".....",
        # "..",
        # "...",
        # "...",
        # ".",
        # "....",
        # "weiwei! is there something in there!? 有走神儿啦。",
        # "..",
        # "...",
        # "...ah-!?",
        # "YOU WERE READING THE CLOCK FOR THAT LONG!?1!?",
        # "[sigh] i need to scold you, really aggressively, in chinese, right now——but I don't have the vocab for it. [sigh].. because. ",
        # "...because. you're. not. Shirely. and if SHE was scolded, she wouldn't even cry. On the other hand you're here close to breaking into tears when hearing OTHER people get scolded. the fuck?",
        # "...what are you talking about now?",
        # "yes, you have to follow school rules. Now Finish your homework.",
        # pau3,
        # "'WAHH I DESERVE IT WAHH' that's YOU.",
        # "fuck off and go to bed.",
        # "go to bed.",
        # "..........",
        # "给我滚出去。",
        # "leave.",
        # " "# i need this one for filler for some reason. and taking out -1 from the len() aftermath causes errors.
    ]
    random.shuffle(dialogueVoice3_devlist) #randomize voice3 lines.
    dialogueVoice3_devlist.append("") # add the empty one at the end which i need.

    for i in range(0, len(dialogueVoice3_devlist), 1): # Voice3's.
        dialogueVoice3[i] = dialogueVoice3_devlist[i]


    dialogueVoice4 = {}
    dialogueVoice4_devlist = [
        "..", #0
        "...ha ha. pedophile btw.",
        pau1, #2
        "this stupid loser doesn't know shit. Checks her books constantly, pretending to find the answer.",
        "shut the fuck up. forever.", #4
        "Pathetic loser with a pathetic life.", #5
        "so you're braindead & she's smart AF. make it make sense.",
        "oh my god SHUT UP",
        "can you just chill for a sec? math isn't this deep, nor that hard.",
        pau2, ##line9 ＭＡＲＫＥＲ
        "Math. You're literally a burning waste barrel waiting to shoot up a school, rape a kid, god knows what else--and you're still trying to do math?? MAFF?? bro and it took you SO LONG to realize this too....how's this gonna go...",
        "yeah, so just give up.",
        "....how are you SO DUMB——Kyora Su. Listen to me. You're braindead. Close your notebook and listen to me. ",
        "How are you so dumb, that you don't even know you're a pedo?", #13
        "SHUT UP AND STOP WHINING! I'm talking to you--oh my dAYS--bro can you focus? No, stop 'focusing' on math (you never do anyway) and start focusing on YOU being a PEDOPHILE. What is wrong with you?!",
        "You just think ａｄｕｌｔ　ｏｎ　ｋｉｄ is normal!? 'you literally do, though.' adult on kid. what's wrong with that? here i was thinking i was being all normal, talking about the rape scene with a cool face-- ",
        "and another thing——! DIdn't you see how disgusted your group mates were? “that's so disgusting!” she exclaimed. then why. WHy,", 
        " oh why, didn't you react the same? instead, you just shrugged, and said 'oh, he was raping the boy?'",
        "OH MY FUCKING——??!?", #line18
        "u don't even understand...how insane that is, holy fuck.",
        "nottomention you already read this book before. like 3 times. HOW HAVE YOU NEVER NEVER NEVER NOTICED IT WHAT THE HELL KY.",
        "Ok fine! youwinyouwin! canyoujustleavemealone-", # line 21 devnote: this is when future kyora responds to futureself: prior to line 21, 18 yr old Ky was only responding to g10 Ky.
        "ａ　ｐｅｄｏ　ｓａｙｉｎｇ　ｌｅａｖｅ　ｍｅ　ａｌｏｎｅ　ｉｓ　ｃｒａｚｙ．", # half width temporarily used to represent the '2nd future kyora' (the one talking to the '1st future kyora.')
        "oh-! i mean. of course! so--",
        "ｗｏｏｄｃｈｉｐｐｅｒ．",
        "...i don't, have a woodchipper....",
        "Ｌｏｓｅｒ．",
        "l——loser.............................................................." "anyways, so, I hold a model gun to my head to scare Ky into reading, but she just persists in unworking. ",
        "[so what you're saying is, her brain is chalkful of porn?]", # Ky speaks to herself in brackets. 
        "i-..tha——....I don't need to answer——so holier than thou—because it doesn't matter....",
        "...anyways..! ....", #line30
        "....?", #line31
        "weiwei! is there something in there!? 欸，有走神儿啦。",
        "。。。",
        "。。。。what do you have to boast about? you're stuffed to the brim with pride, pedophilia, paraphilia, who knows what else--yet you still boast?",
        "...ah-!?",
        "YOU WERE READING THE CLOCK FOR THAT LONG!?1!?", #line36
        "[sigh], i need to scold you, really aggressively, in chinese, right now——but I don't have the vocab for it. [sigh].. because, ",
        "...because. you're. not. Shirely. and if SHE was scolded, she wouldn't even cry. On the other hand, you're here close to breaking into tears when hearing OTHER people get scolded. the fuck?",
        "...what are you talking about now?",
        "yes, you have to follow school rules. Now. Finish your homework.",
        pau3,
        "“WAHH I DESERVE IT WAHH” that's YOU.",
        "fuck off and go to bed.",
        "go to bed.",
        "..........",
        "给我滚出去。", # for this line, have Ky turned to g10Ky, impatiently giving her the finger. 
        "。。。Leave.",
        " "
    ]

    for i in range(0, len(dialogueVoice4_devlist), 1):
        dialogueVoice4[i] = dialogueVoice4_devlist[i]

    Voice = list((dialogueGirl, dialogueVoice3, dialogueVoice4))



    # image handling #how to handle images: 3 dictionarys in one list: key --> number equal to lineIndex. Value --> the image.
    voice1_BGimages = {0: "voice1bg1.png", 3: "voice1bg2.png", 10: "One.png"}
    voice3_BGimages = {}
    voice4_BGimages = {}
    BGimages = list((voice1_BGimages, voice3_BGimages, voice4_BGimages))

    BGimages_2 = ["voice1bg1.png", "voice1bg2.png", "One.png"] # new! use this instead of the og BGimages.
    BGimages_2_index = 0 # add 1 to this variable everytime a pause system initiates.  

    voice1_portraitimgs = {
        3: "portrait voice1 eyesshut ponder", 
        4: "portrait voice1 pride", 
        5: "portrait voice1 determined eyeopen",
        6: "portrait voice1 determined sideeye",
        8: "portrait voice1 determined eyeopen",
        10: "portrait voice1 relief",
        13: "portrait voice1 neutral eyeopen" ,
        14: "portrait voice1 neutral",
        15: "portrait voice1 eyesshut ponder",
        16: "portrait voice1 determined sideeye",
        17: "portrait voice1 determined eyeopen",
        18: "portrait voice1 determined sideeye",
        20: "portrait voice1 eyesshut ponder",
        22: "portrait voice1 determined eyeopen",
        24: "portrait voice1 determined sideeye",
        35: "portrait voice1 pride", 
        36: "portrait voice1 eyesshut ponder",
        42: "portrait voice1 neutral", # for some reason the portraits after 36 are delayed, so 42 here means 43 in game.
        43: "portrait voice1 relief",
        44: "portrait voice1 fluster2",
        45: "portrait voice1 fluster1",
        47: "portrait voice1 determined eyeopen"
        }
    voice3_spriteimgs = [
        "voice3 sprite1",
        "voice3 sprite2",
        "voice3 sprite3",
        "voice3 sprite4",
        "voice3 sprite5",
        "voice3 sprite6",
        "voice3 sprite7",
        "voice3 sprite8",
        "voice3 sprite9",
        "voice3 sprite10",
        "voice3 sprite11",
        "voice3 sprite12",
        "voice3 sprite13",
        "voice3 sprite14"
        ]
    voice3_portraitimgs = {} #probably won't need any.
    voice4_portraitimgs = {}
    portraitimgs = list((voice1_portraitimgs, voice3_portraitimgs, voice4_portraitimgs))

    voice4_sprites = {  
        -1: "debug idle", 
        3: "voice4 sprite3",
        4: "voice4 sprite4", 
            5: "voice4 sprite4", # (intentionally identical)
            6: "voice4 sprite4", 
            7: "voice4 spriteA", 
            8: "voice4 sprite4", 
            # 9: "voice4 sprite4",  #pause
            10: "voice4 sprite4", 
            11: "voice4 sprite4",
            12: "voice4 sprite4", 
        13: "voice4 sprite13",
        14: "voice4 spriteA",
            15: "voice4 spriteA",
            16: "voice4 sprite13",
            17: "voice4 sprite4", # 17: "voice4 sprite14", 
            18: "voice4 sprite18", # (the stressed out angry crash out one)
            19: "voice4 sprite4", 
            20: "voice4 sprite4", 
            21: "voice4 sprite13", #ok fine youwinyouwin
            22: "voice4 sprite13", 
            23: "voice4 sprite13", 
            24: "voice4 sprite13", # woodchipper
            25: "voice4 sprite4", 
            26: "voice4 sprite13", 
            27: "voice4 sprite4", 
            28: "voice4 sprite13", 
            29: "voice4 sprite4",
        30: "voice4 sprite30",
        31: "voice4 sprite31",
            32: "voice4 sprite31",
            33: "voice4 sprite calm",
        34: "voice4 sprite4",
            35: "voice4 spriteDiscomfort",
        36: "voice4 sprite18",  # (..use it twice? degenerates are known for petty crashouts.)
        37: "voice4 spriteA",
            38: "voice4 sprite4",
            39: "voice4 sprite4",
            40: "voice4 sprite4",
        # 41: "voice4 sprite37", #from here on out have Ky sit indifferently, patiently waiting for g10Ky to leave. 
            42: "voice4 sprite37", 
            43: "voice4 sprite37",
            44: "voice4 sprite37",
            45: "voice4 spriteSip",
            46: "voice4 sprite30sth finger", # (中指　"middle finger")
            47: "voice4 spriteFinal",
        }


#random python variables.
init python:
    lineIndex = 0 # the current line of dialogue the plot is on. start counting at 0 to match python lists.
    voiceIndex = 0 # the current voice selected. ditto. 
    # 0: girl
    # 1: voice3 (colour: blue)
    # 2: voice4
    gameEnd = False
    isPausing = False # used to make shift keys fire nothing, whenever renpy is pausing.




    voiceIndexIconList = ["to voice1.png", "to voice3.png", "to voice4.png"]



transform notify_appear: # i need this for voiceNotify to fade in and out.
    on show:
        xalign 0.5 #center x.
        yalign 0.5 # center y.
        alpha 0
        linear 0.1 alpha 1.0
    on hide:
        linear 0.2 alpha 0.0


screen voiceNotify(imagelist = voiceIndexIconList):
    # image Image("to voice1.png")
    zorder 11
    # style_prefix "notify"
    
    frame at notify_appear:
        background None
        add imagelist[voiceIndex] #align (0.5, 0.5)
    # timer 2 action Hide('voiceNotify', fade) # don't use Hide()'s fade arg. otherwise the entire screen will fade. 
    timer 0.5 action Hide('voiceNotify') # you gotta use a transform object to have only the icon fade out.




# detect single shift key presses.
screen screen_ShiftDetector(): 
    key "K_LSHIFT" action [Show("voiceNotify"), Jump("voiceIndexCycler")]
        # so everytime you press SHIFT (左), it's gonna jump to the appropriate index cycler, 
        # which sets the next voice in the cycle, and then it jumps to <gameloop> asap,
        # which speaks.

    key "K_RSHIFT" action [Show("voiceNotify"), Jump("voiceIndexCycler")]
    # key "shift_K_RSHIFT" action [Show("voiceNotify"), Jump("REVERSEvoiceIndexCycler")] 
    key "K_ESCAPE" action [Show("voiceNotify"), Jump("REVERSEvoiceIndexCycler")]

    key "mouseup_3" action NullAction()
    key "mouseup_4" action [Show("voiceNotify"), Jump("REVERSEvoiceIndexCycler")] # <'26 11 10 4:53>: use scroll wheels to switch voice wheels.
    key "mouseup_5" action [Show("voiceNotify"), Jump("voiceIndexCycler")] 
    key "anyrepeat_K_PAGEUP" action [Show("voiceNotify"), Jump("REVERSEvoiceIndexCycler")]
    key "anyrepeat_KP_PAGEUP" action [Show("voiceNotify"), Jump("REVERSEvoiceIndexCycler")]
    key "anyrepeat_K_PAGEDOWN" action [Show("voiceNotify"), Jump("voiceIndexCycler")]
    key "anyrepeat_KP_PAGEDOWN" action [Show("voiceNotify"), Jump("voiceIndexCycler")]

    # key "K_LALT" action Notify("left alt!") # make 左右alt keys switch voice wheels too.
    # key "K_RALT" action Notify("R alt!")

    # key "K_q" action Quit() # (altf4 alternative. K_q != q. ) # (already handled in options.rpy)


screen switchOverwriter(): 
    zorder 9999999999999
    
    # frame: # ui for debug
    #     xalign 0.05  
    #     yalign 0.05 
    #     padding (10, 10)
        # text "[]" 
            #"HAHAHAH"
            # xysize (300, 30)
            # left_bar "#ff4d4d" 
            # right_bar "#333333"

    key "K_LSHIFT" action NullAction()
    key "K_RSHIFT" action NullAction()
    key "K_ESCAPE" action NullAction()
    key "mouseup_4" action NullAction() 
    key "mouseup_5" action NullAction() 
    key 'anyrepeat_K_PAGEUP' action NullAction() 
    key 'anyrepeat_KP_PAGEUP' action NullAction()
    key 'anyrepeat_K_PAGEDOWN' action NullAction() 
    key 'anyrepeat_KP_PAGEDOWN' action NullAction()

    # disable ability to hide screens.
    key "h" action NullAction()
    key "noshift_K_h" action NullAction()
    key "mouseup_2" action NullAction()


# # detect both individual and collaborative shifts. (Gemini(modded)) # <'26 11 9 18:00>: for some reason this breaks the og one and I can't figure out how to just use the Gemini one. 
# default left_pressed = False
# default right_pressed = False

# screen multi_key_detector():
#     # Track 左
#     key "anymod_K_LSHIFT" action SetVariable("left_pressed", True)
#     key "keyup_anymod_K_LSHIFT" action SetVariable("left_pressed", False)

#     # Track 右
#     key "anymod_K_RSHIFT" action SetVariable("right_pressed", True)
#     key "keyup_anymod_K_RSHIFT" action SetVariable("right_pressed", False)

#     if left_pressed == True and right_pressed == False:
#         jump ("voiceIndexCycler") 

#     # vbox:
#         # align (0.5, 0.5)
#         # spacing 10
#         # text "Left Shift Held: [left_pressed]"
#         # text "Right Shift Held: [right_pressed]"


# '26 11 9 14:46 i'm gonna need variables for current line and current voice index.



label voiceIndexCycler: 
    $ voiceIndex = (voiceIndex + 1) % len(Voice)
    # $ voiceIndex = 0
    jump gameloop


label REVERSEvoiceIndexCycler: 
    $ voiceIndex = (voiceIndex - 1) % len(Voice)
    # $ voiceIndex = 0
    jump gameloop


screen portraitDisplay(portrait = "One.png"):
    add portrait
    add "portrait voice1 frame.png"



screen voice3Elements(): #screen to show all of voice3's stuff when it's on. 
    zorder 10

    add Image("voice3 layer faceA.png")
    
    $ myNum = renpy.random.randint(0, len(voice3_spriteimgs) - 1)       
    add voice3_spriteimgs[myNum]

    # add "animatedBlue" #voice3_portraitBGimgs[random.randint(0, len(voice3_portraitBGimgs) - 1)]
    add "animatedVignette" 




screen voice4Elements(x = 0, y = 0):#charimage=None):
    zorder 10
    # add charimage
    add Image("minivignette.png")

    #{girl2 testing}
    # add Image(charimage) #at voice4_slide
    # if charimage != None:
    #     add Image(charimage)
    if lineIndex in voice4_sprites:
        add Image(voice4_sprites[lineIndex] + ".png")  # add girl2 body sprite. 
        # if you have time, make it so that I don't have to 
        #  edit the kra file everytime i want to change how the sprite appears ingame.
        #   i can't use 'show eileen happy' inside screens. 

transform voice4_slide(): # unused (for now.)
    linear 1.0 yalign 1.0


image animatedVignette: # messy animation for voice3's visual effects.
    "vignette1.png"
    pause 0.8
    "vignette2.png"
    pause 0.8
    repeat

# init python: #a function to randomize animatedBlue.
#     rndmBlueFrameIndex = 0
#     def randomBlueFrame():
#         # rndmBlueFrameIndex = 0
#         # global voice3_spriteimgs
#         rndmBlueFrameIndex = renpy.random.randint(0, len(voice3_spriteimgs) - 1)
#         return rndmBlueFrameIndex


# image animatedBlue: #Blue (voice3) resembles randomized handwritten notes.

#     # $ myNum = renpy.random.randint(0, len(voice3_spriteimgs) - 1)
    
#     voice3_spriteimgs[myNum]
#     pause 0.5
#     # function randomBlueFrame()
    
#     # voice3_spriteimgs[renpy.random.randint(0, len(voice3_spriteimgs) - 1)]
#     # pause 0.5
#     repeat



screen pseudo_scene(a):
    zorder -1
    add a

screen background(a):
    # zorder 1
    add a


# Game. much of the game exists here. 
label gameloop:
    if lineIndex < len(Voice[voiceIndex]) - 1: #if we haven't run out of lines, 
        if isinstance(Voice[voiceIndex][lineIndex], int): # is the key a pause though? is: pause. isn't: speak.
            show screen switchOverwriter
            hide screen portraitDisplay

            $ renpy.pause(Voice[voiceIndex][lineIndex], hard = True)
            scene voice4 sprite monster # not a new scene: just here to give fade transition.

            # show screen portraitDisplay
            hide screen switchOverwriter

            $ BGimages_2_index += 1


        
        else:
            $ """rewritten code"""
            if voiceIndex == 0: ### vindex 0 <--> Girl <--> Voice1
                #display Girl bg and portrait.
                if BGimages_2_index in BGimages_2:
                    show screen background(BGimages_2[BGimages_2_index])

                if lineIndex in portraitimgs[voiceIndex]:
                    show screen portraitDisplay(portraitimgs[voiceIndex][lineIndex])
                $ renpy.music.set_volume(0.0, channel = "track_three")
                $ renpy.music.set_volume(0.0, channel = "track_four")
                show screen pseudo_scene("canvasgray")
                hide screen voice3Elements
                hide screen voice4Elements
                "[Voice[voiceIndex][lineIndex]]"

            elif voiceIndex == 1: ### vindex 1 <--> Blue <--> Voice3
                #display Blue bg and portrait.
                $ renpy.music.set_volume(t3maxvol, channel = "track_three")
                $ renpy.music.set_volume(t4maxvol, channel = "track_four")
                show screen voice3Elements()
                show screen pseudo_scene("canvas")
                "{color=#0000FF}[Voice[voiceIndex][lineIndex]]{/color}"
                

            elif voiceIndex == 2: ### vindex 2 <--> Girl2 <--> Voice4
                #display Girl2 bg and portrait. 
                if BGimages_2_index in BGimages_2:
                    show screen background(BGimages_2[BGimages_2_index]) # bg is in sync with Girl1.
                if lineIndex in portraitimgs[0]:
                    show screen portraitDisplay(portraitimgs[0][lineIndex]) # show Girl1 portraits here too.
                $ renpy.music.set_volume(0.0, channel = "track_three")
                $ renpy.music.set_volume(t4maxvol, channel = "track_four")
                if lineIndex in voice4_sprites:
                    # show screen voice4Elements(voice4_sprites[lineIndex])
                    show screen voice4Elements()
                else:
                    show screen voice4Elements()
                
                show screen pseudo_scene("canvasgray")
                "{color=#FF0059}[Voice[voiceIndex][lineIndex]]{/color}"
                
            

            $ """debug"""
            # p "[[current voice: [str(voiceIndex)]]"
            # p "[[current line: [lineIndex]]"
            # p "[[final line: [len(Voice[0]) - 1]]"

            $ """OG code (confusing + doesn't work anymore)"""
            # if lineIndex in BGimages[voiceIndex]: #if there is an image to show with this dialogueline to begin with,
            #     show screen background(BGimages[voiceIndex][lineIndex])
            #     # show expression BGimages[voiceIndex][lineIndex] # show it.
            # # show voice1bg1


            # elif voiceIndex == 2: # if there's nothing to show here but voice4 is selected, 
            #     if lineIndex in BGimages[0]: # if voice1 has a new bg to show,
            #         show screen background(BGimages[0][lineIndex]) # make sure voice1 bg is updated. 
            #         # explanation: voice4 and voice1 (referenced via voiceIndex 2 and 0) need synced backgrounds.


            # if lineIndex in portraitimgs[voiceIndex]: # if there is a portrait img to show for this line, 
            #     show screen portraitDisplay(portraitimgs[voiceIndex][lineIndex]) # show it.

            #     # if voiceIndex == 2:
            #     #     show screen portraitDisplay(portraitimgs[0][lineIndex]) # update voice1 portrait (if it's voice4).
            
            # elif voiceIndex == 2: # if there's no portrait to show here BUT voice4 is selected,
            #     if lineIndex in portraitimgs[0]: # if voice1 has a new portrait to show,
            #         show screen portraitDisplay(portraitimgs[0][lineIndex])
            #         # explanation: voice4 and voice1 (referenced via voiceIndex 2 and 0) need synced girl portraits.
                
            # if voiceIndex == 1:# handling font colours. voice3 speaks in blue.
            #     $ renpy.music.set_volume(t3maxvol, channel = "track_three")
            #     $ renpy.music.set_volume(t4maxvol, channel = "track_four")

            #     show screen pseudo_scene("canvas") # using my makeshift scene statement. 
            #     show screen voice3Elements
            #     "{color=#0000FF}[Voice[voiceIndex][lineIndex]]{/color}" #this is bugging out after making blue sprites frames.

            # else: 
            #     if voiceIndex == 2: # check 2 by itself to adjust music. and voice4 exclusive images. 
            #         $ renpy.music.set_volume(0.0, channel = "track_three")
            #         $ renpy.music.set_volume(t4maxvol, channel = "track_four")
            #         if lineIndex in voice4_sprites:
            #             show screen voice4Elements(voice4_sprites[lineIndex])
            #             "{color=#FF0059}[Voice[voiceIndex][lineIndex]]{/color}"
            #         else:
            #             show screen voice4Elements()
            #             "[Voice[voiceIndex][lineIndex]]"
            #     else:
            #         $ renpy.music.set_volume(0.0, channel = "track_three")
            #         $ renpy.music.set_volume(0.0, channel = "track_four")
            #         hide screen voice4Elements
            #         "[Voice[voiceIndex][lineIndex]]"

            #     show screen pseudo_scene("canvasgray")
            #     hide screen voice3Elements  
                # "[Voice[voiceIndex][lineIndex]]"

    

        $ lineIndex += 1
        jump gameloop

    else: 
        jump gameEnding # jump gameEnding


label gameEnding:
    scene black #with dissolve
    show screen switchOverwriter #optional ending time thing.
    hide screen portraitDisplay
    hide screen pseudo_scene
    hide screen background
    hide screen voice3Elements
    hide screen voice4Elements

    # scene black
    $ renpy.pause(2, hard = True)
    hide screen switchOverwriter
    return



init python:
    renpy.music.register_channel("track_one", "music", loop=True)  # (voice1/girl).
    renpy.music.register_channel("track_three", "music", loop=True)# (voice3/blue).
    renpy.music.register_channel("track_four", "music", loop=True) # (voice4/girl2).
    
    t3maxvol = 1.0
    t4maxvol = 0.8




$ """Splash Screens""" # used for trigger warnings
# screen spsc_captions(): # u don't need captions though
#     zorder 99
#     text "{color=#ff0000}Happy birthday, Kyora Su!{/color}" xalign 0.0 yalign 0.0

image splash = "splash.png"
image titlecard = "titlecard.png"
label splashscreen:
    show screen spsc_skipper
    show screen switchOverwriter
    $ t = 0.5
    scene black
    $ renpy.pause(1)
    
    show splash # title splash
    
    play sound "synth.mp3" # Just play it once here if at all.
    $ renpy.pause(3, hard = True)

    scene black
    $ renpy.pause(1)
    
    # play sound "synth.mp3"
    show text "{size=60}{color=#ff0000}ｗａｒｎｉｎｇ：　１８＋　ｏｎｌｙ．{/color}{/size}" #with fade
    $ renpy.pause(6, hard = True)
    scene black #withfade
    $ renpy.pause(t, hard = True)

    # play sound "synth.mp3"
    show text "{size=60}{color=#ff0000}ｗａｒｎｉｎｇ： flashing lights.{/color}{/size}"# with fade
    $ renpy.pause(6, hard = True)
    scene black 
    $ renpy.pause(t, hard = True)

    # play sound "synth.mp3"
    show text "{size=60}{color=#ff0000}ｗａｒｎｉｎｇ： pedophilia & paraphilia.{/color}{/size}" 
    $ renpy.pause(6, hard = True)
    scene black 
    $ renpy.pause(t, hard = True)

    # show text "{size=60}{color=#ff0000}ｗａｒｎｉｎｇ： disgusting subject matter. {/color}{/size}"
    # play sound "synth.mp3"
    show text "{size=60}{color=#ff0000}ｗａｒｎｉｎｇ： frequent profanity.{/color}{/size}"
    $ renpy.pause(6, hard = True)

    # show text "{size=60}{color=#ff0000}ｗａｒｎｉｎｇ：  unpleasant.{/color}{/size}"
    hide screen spsc_skipper
    scene black 
    $ renpy.pause(2, hard = True)

    show titlecard with dissolve # birthday card
    $ renpy.pause(10, hard = True)

    scene black with dissolve
    $ renpy.pause(2, hard = True)

    
    label spsc_end:
        hide screen spsc_skipper
        hide screen switchOverwriter
        return

screen spsc_skipper():
    key "K_KP5" action [Jump("spsc_end")] # (if you use KP_5, numlock must be on)

# The game starts here.
label start:
    play track_one "drums1.mp3"
    play track_three "drums3.mp3" #volume 0.8
    play track_four "drums4.mp3"
    $ renpy.music.set_volume(t3maxvol, channel = "track_three")
    $ renpy.music.set_volume(t4maxvol, channel = "track_four")

    # $ quick_menu = False # I already disabled this in screens.rpy.
    scene voice4 sprite monster
    show screen screen_ShiftDetector # show it otherwise it does nothing.
    # show screen multi_key_detector 
    jump gameloop
    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    # scene bg room

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    # show eileen happy


    
