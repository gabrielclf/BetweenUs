label juliano_route.scene_6_1:
    ## Scripts
    # Guilherme avança para a direita
    transform guilherme_caminhar:
        xoffset 0
        ease 1.4 xoffset 400
    
    #Cena 6.1 rotajuliano
    #(Campus, Guilherme e Juliano)
    scene bg uneb_dcv with fade
    show guilherme at char_center with dissolve
    $ sum_relationship("juliano", 20)
    
    narrador "Não vi motivos para descartar o convite do Juliano então o segui para ajudar com a proposta."
    narrador "Não havia me atentado que era realmente um assunto que estava a todo vapor entre os alunos e aparentemente todo corpo docente."
    show guilherme worried
    narrador "Enquanto caminhávamos eu o escutava falar que existia um boato sobre o veterano desaparecido, algo como um desentendimento com um outro rapaz da educação física..."
    narrador "As características me fizeram pensar em Diego e embora eu o conheça há muito tempo, mas não tenha contato com ele, não consigo imaginá-lo presente nesse tipo de discussão, mas será?"

    #(Quarto de Guilherme)
    scene bg gui_room with fade
    show guilherme thougthful at char_center with dissolve
    narrador "Eu me sinto meio estranho desde ontem, descobrir aquelas informações sobre o desaparecimento de um aluno e as características do estudante de educação física que ele teve um desentendimento antes de sumir me dão um nó no estômago."
    g "Diego seria capaz de algo assim? Por qual motivo? Mas é só um boato…"

    #(Campus, Guilherme e Diego)
    scene bg uneb_entrance with fade
    show guilherme smiling at char_leftmost with dissolve
    g "Nossa, tem um tempo até minha aula começar. Vou caminhar um pouco até dar o horário."    
    show guilherme at guilherme_caminhar
    $ renpy.pause(0.3, hard=True)

    scene bg uneb_dcv with fade
    show guilherme smiling at char_leftmost
    d "Guilherme!"
    show diego raised_hand_smiling at char_rightmost with dissolve
    g "Ah, oi Diego."
    show diego smiling
    d "Você sumiu ontem e não respondeu sobre a carona de hoje. Aconteceu alguma coisa?"
    g "Ahh… Não… Eu não queria incomodar mesmo…"
    d "Não é incômodo, cara! Sua casa fica no meu caminho."
    show diego worried
    d "Mas e aí? Você ficou sabendo do garoto desaparecido? Nem aqui dentro temos segurança, né?"
    show guilherme worried
    g "Você... Conhecia ele?"
    show diego serious
    d "Acho que já vi ele treinando vôlei na quadra. Mas não conhecia não."
    show guilherme questioning
    g "Vocês nunca se falaram?"
    d "Que eu lembre não. "
    g "Entendi."
    show diego smiling
    d "Ah, vou ter um treino hoje antes de voltar pra casa, se quiser pode ir assistir e a gente volta junto."
    show guilherme smiling
    g "Beleza."

    jump main_route.scene_7

label juliano_route.scene_8_1:
#Cena 8.1 Rota Juliano
#CENÁRIO - Campus
#	PERSONAGENS - Guilherme, Juliano
    scene bg uneb_dcv with fade
    show guilherme serious at char_leftmost
    show ramon serious at char_rightmost
    with dissolve

    g "Acho que o Ramón quer ficar sozinho. Vou encontrar com o Juliano, talvez ele saiba o que aconteceu."
    
    scene bg school_corridor with fade
    show guilherme smiling at char_leftmost with dissolve

    g "Juliano!"

    show juliano smiling at char_rightmost with dissolve
    $ sum_relationship("juliano", 20)
    j "Olha só quem apareceu! Veio me fazer companhia de novo?"
    g "Talvez. Mas, dessa vez, vim falar de outra coisa."
    j "O que foi?"
    g "Você me mandou uma mensagem falando sobre um estudante. Sabe o que aconteceu?"
    narrador "Juliano ficou mais sério e olhou ao redor antes de me responder."
    show juliano scared
    j "Ouvi umas coisas por aí. Parece que o Ramón se envolveu com gente errada."
    show guilherme scared
    g "O Ramón? Você tá falando do Ramón da Psicologia?"
    show juliano serious
    j "Esse mesmo. Dizem que ele tava andando com pessoas envolvidas com drogas. Não sei se é verdade, mas foi o que chegou até mim."
    g "Você tá dizendo que ele usa drogas?"
    j "Tô dizendo que ouvi rumores. É diferente. Não vou afirmar algo que não posso provar."
    show guilherme sad
    g "Hoje encontrei o Ramón machucado... Ele parecia desorientado e ficou muito agressivo comigo."
    j "Sério? Então talvez tenha acontecido alguma coisa mesmo."
    g "Você sabe quem poderia estar envolvido?"
    j "Não faço ideia. Mas, se alguém tá tentando esconder alguma coisa, talvez seja melhor prestar atenção em quem anda fazendo perguntas demais."
    show guilherme scared
    g "Como assim?"
    j "Só tô dizendo que nem todo mundo gosta de ser investigado, Guilherme. Principalmente quando tem algo a perder."
    narrador "Eu senti um arrepio na espinha quando ele disse isso. Acho que ele percebeu e tentou voltar ao tom descontraído. Talvez ele só esteja evitando aprofundar o assunto."
    show guilherme serious
    narrador "O Juliano parece saber mais do que tá dizendo. Ainda assim, os rumores sobre Ramón podem ser apenas fofocas. Preciso separar o que é fato do que é especulação."
    g "Valeu por me contar. Vou tentar descobrir o que realmente aconteceu."
    show juliano smiling
    j "Só toma cuidado, tá? Não quero que você acabe se metendo em problemas."
    hide juliano char_rightmost with dissolve
    narrador "Eu me despedi dele, mas continuo pensando nas palavras de Juliano."

    jump main_route.scene_9

label juliano_route.scene_12_1:
    ## SCRIPTS

    # Guilherme avança para cima do Juliano.
    transform avanca_guilherme:
        xoffset 0
        ease 0.35 xoffset 500

    # Juliano tenta escapar para a direita.
    transform tenta_fugir_juliano:
        parallel:
            ease 0.25 xoffset 100
            ease 0.35 xoffset 180
        parallel:
            ease 0.12 yoffset -20
            ease 0.12 yoffset 0

    # Juliano tropeça na cadeira.
    transform tropeca_juliano:
        parallel:
            ease 0.12 xoffset 210
            ease 0.08 xoffset 170
        parallel:
            ease 0.08 yoffset -35
            ease 0.12 yoffset 0

    # Guilherme se abaixa para pegar o celular.
    transform abaixa_guilherme:
        parallel:
            ease 0.18 yoffset 200

    # Guilherme se levanta com o celular.
    transform levanta_guilherme:
        parallel:
            ease 0.2 yoffset 0
        parallel:
            ease 0.2 xoffset 0

    # Juliano tenta alcançar o aparelho.
    transform alcanca_juliano:
        parallel:
            ease 0.15 xoffset -3
        parallel:
            ease 0.1 yoffset 200

    transform levanta_juliano:
        parallel:
            ease 0.2 yoffset 0

    ## CENA 12.1: Rota Juliano
    ## CENÁRIO - Corredor de Aulas, Rádio Universitária
    ## PERSONAGENS - Guilherme, Juliano
    scene bg school_corridor with fade
    show juliano scared at char_rightmost
    show guilherme serious at char_leftmost
    with dissolve

    g "{=pensamento}\"Bom, acho que descobrindo quem está ameaçando o Juliano vou ter mais pistas sobre quem está fazendo esse caos todo.\""
    g "Juliano, podemos ir pra rádio? Tem alguém lá agora? A gente pode usar algum computador lá?"
    $ sum_relationship("juliano", 20)
    show juliano serious at char_rightmost
    j "Podemos sim. O pessoal tá almoçando agora."
    show juliano at smooth_invert_x
    
    scene bg radio with fade
    show juliano serious at char_right, invert_x
    show guilherme serious at char_leftmost
    with dissolve
    narrador "Acompanhei o Juliano até o prédio de Comunicação, a Rádio era pequena mas tinha muitos equipamentos que pareciam bem caros..."
    narrador "Juliano caminha encolhido e apreensivo, olhando constantemente para os lados."
    show juliano at char_right, smooth_uninvert_x
    show juliano scared
    j "Ainda bem que você tá comigo, eu tô apavorado...{w=0.3} Olha aqui no meu celular, a pessoa diz claramente que eu vou ser o próximo!"
    narrador "Eu mandei mensagem pra um amigo da aula de Programação. Ele pediu alguns arquivos e acessos e mandamos pra ele."
    narrador "A cada momento o Juliano ficava ainda mais nervoso. Eu tentava acalmar ele, mas não parecia funcionar."
    g "Calma, Juliano! Eu confio nesse amigo, ele sabe o que tá fazendo e vai te ajudar."
    j "Quem tá me ameaçando vai descobrir que sabemos quem ele é, é melhor deixar pra lá..."
    g "Calma... Não tem co..."
    play sound sfx_CellphoneVibrating
    narrador "Antes de terminar a frase recebi uma mensagem do meu amigo. Então a li em voz alta..."
    g "{=pensamento}\"O tipo de encriptação, o endereço IP e o nome do dispositivo que enviou essas ameaças são exatamente iguais aos arquivos do formulário de Jhonatas que está desaparecido.\"{/pensamento}, meu amigo disse."
    j "Ah, sério? Que coincidência estranha, não é mesmo?"
    narrador "O jeito como Juliano encolheu os ombros ao falar e seu tom de voz me fizeram franzir o cenho, não acho que seja coisa da minha cabeça, mas sua questão não me pareceu genuína..."
    narrador "Olhei meu celular mais uma vez e o jeito quase que descontraído que ele demonstra perante a uma acusação tão séria."
    show guilherme questioning
    g "Você disse que não conhecia o Jhonatas e que não sabia nada sobre ele, Juliano... Como é que o aparelho pessoal dele foi usado para mandar ameaças para o seu perfil?"
    show juliano scared
    j "Ah... bom... e-eu... quer dizer! É óbvio, né?! A pessoa que sequestrou ele deve estar me ameaçando pelo celular dele!"
    show guilherme serious
    play sound sfx_CellphoneVibrating
    narrador "Fiquei em silêncio por alguns segundos. Não tinha pensado por esse lado..."
    play sound sfx_CellphoneVibrating
    narrador "A confusão tomou conta de mim. Meu amigo estava me enchendo de mensagens, falando pra eu sair da rádio o mais rápido possível. Eu não consigo entender..."
    play sound sfx_CellphoneVibrating
    narrador "Mais uma mensagem chega:"
    narrador "{=pensamento}\"Esse registro só aparece quando o arquivo é criado direto do dispositivo, ou seja: o celular do Jhonatas. E eu consegui localizar o aparelho... Ele está na sala da rádio.\""
    narrador "{=pensamento}\"Você precisa sair daí agora!\""
    show guilherme questioning
    g "Juliano! Me mostre o que você tem nos bolsos!"
    j "O quê? Pra que isso?"
    g "Você tem outro celular?"
    j "Não! Claro que não! Olha aqui meu celular!"
    narrador "Eu fiquei tão nervoso que uma névoa parece que se instaurou na minha mente. Eu fui pra cima do Juliano."

    # Guilherme avança.
    show guilherme at avanca_guilherme
    with hpunch

    # Juliano tenta desviar.
    show juliano at char_right, tenta_fugir_juliano

    show guilherme angry
    g "Me mostre seus bolsos"
    j "Não!!! Você está maluco??"

    # Juliano esbarra na cadeira e o celular cai.
    show juliano at char_right, tropeca_juliano
    with vpunch

    play sound sfx_DrawerOpening

    narrador "Juliano começou a desviar de mim e esbarrou em uma cadeira. Outro celular caiu no chão do bolso dele."

    # Os dois tentam pegar o aparelho.
    show guilherme at abaixa_guilherme
    show juliano at char_right, alcanca_juliano
    with hpunch

    # Guilherme consegue pegar primeiro.
    show guilherme at levanta_guilherme
    $ renpy.pause(0.1, hard=True)
    show juliano at char_right, levanta_juliano

    narrador "Nós dois avançamos rapidamente pra pegar, mas consegui ser mais rápido. A tela inicial tinha a foto de um rapaz, Jhonatas..."
    g "Juliano… Você quer me explicar o que é isso aqui ou era você por trás de tudo esse tempo todo?"

    jump main_route.scene_13


    

label juliano_route.scene_15_1:
    ## CENA 15.1: Rota Juliano
    ## CENÁRIO - Rádio Universitária
    ## PERSONAGENS - Guilherme, Juliano, Ramón e Diego

    g "{=pensamento}\"Eu não posso colocar nenhum dos dois em perigo...\""
    g "Tudo bem, Juliano... Eu fico com você. Mas deixa eles em paz!"
    r "Você ficou maluco, Guilherme?!{w=0.2} Depois de tudo o que esse monstro confessou e fez com a gente?!"
    d "Você não pode estar falando sério, Guilherme!{w=.2} Ele é um perigo pra você!"
    j "Já ouviram ele! Rua! O Guilherme é MEU!"
    g "Vão embora, por favor! É pro bem de vocês..."
    narrador "Os dois saíram sozinhos, sem entender nada e discutindo furiosos, enquanto fiquei sozinho com meu perseguidor..."

    hide ramon
    hide diego
    with dissolve

    show guilherme:
        parallel:
            xalign 0.25
            xanchor 0.5
            yalign 1.0
            zoom 0.6
        parallel:
            ease 0.55 zoom 0.65
    show juliano:
        parallel:
            xalign 0.75
            xanchor 0.5
            yalign 1.0
            zoom 0.6
        parallel:
            ease 0.5 zoom 0.65
    with move

    pause 1.0