label ramon_route.scene_6_2:
    narrador "O convite do Juliano veio no mesmo instante em que meu celular apitou com a mensagem de Ramón avisando que poderia pegar o livro com ele."
    narrador "Me despedi do Juliano e ele pareceu um pouco decepcionado."

    scene bg restaurant with fade
#CENÁRIO - Cafeteria, Interior do carro de Diego
#PERSONAGENS - Guilherme, Ramón
#DIÁLOGOS
#(Cafeteria)

    show guilherme at char_leftmost with dissolve
    show ramon at char_rightmost with dissolve
    narrador "Chegando na cafeteria, foi fácil encontrar o Ramón."
    $ sum_relationship("ramon", 20)
    narrador "Nossa conversa se destacou em perfis psicológicos, o que me fez levantar o assunto sobre o aluno desaparecido."
    narrador "Ramón estava com o notebook aberto onde posters mostravam matérias sobre ele."
    g "Conseguiu terminar o que precisava com o livro? Não era para se sentir pressionado."
    r "Sem pressão, e sim, terminei. Deixei algumas marcações em azul para você, talvez te ajude nos links dos seus estudos com perfis psicológicos." 
    g "Caramba, Valeu! A propósito, o que esses posts dizem? Eu não fazia ideia que alguém havia desaparecido."
    show ramon serious
    r "Exatamente sobre isso: O desaparecimento."
    r "Todo mundo está meio receoso, curioso e com medo, e não é para menos, pode-se esperar o pior de um desaparecimento e principalmente sem a ideia que querem algo em troca, entende?"
    r "Pode ser o fim para alguém, e caso não seja, que inferno essa pessoa pode estar passando?"
    show guilherme serious
    g "É… Eu nem consigo imaginar o que pode estar acontecendo. É bem apavorante. Você conhecia o rapaz que desapareceu?"
    r "Hm, não. Mas eu olhei as redes sociais dele mais cedo. Ele é do seu curso também."
    g "Um veterano?"
    r "Sim, olha aqui."
    narrador "Ramón me mostrou uma rede social do rapaz desaparecido. Ele postava bastante..."
    narrador "O último post dele foi sobre ter visto um calouro interessante no curso de Jogos Digitais…"
    show guilherme scared
    narrador "Ele até parece me descrever. Isso é muito estranho. Estou sentindo calafrios, vou mudar de assunto"
    show guilherme smiling
    g "Ah, você tinha dito que gosta de unir Psicologia e Música. Eu fiquei curioso…"
    show ramon smiling
    r "Ah, claro! Posso te mostrar alguns estudos que tenho feito."

    scene black with fade

    narrador "Fiquei na cafeteria com Ramón por cerca de duas horas. Ele me mostrou um estudo que fez sobre a música \"Make Up You Mine\" de \"Florence and the Machine\"."
    g "{=pensamento}\"Que coincidência! Lembro de ter escutado uma música dessa banda pela manhã na carona.\""
    narrador "Depois ele me mostrou alguns mapeamentos que ele faz usando os perfis psicológicos e arquétipos em notícias de jornal."
    narrador "Parecia meio macabro, mas talvez fosse útil. Voltei pra casa e demorei a pegar no sono, mas precisava acordar cedo pra aula amanhã."

#(Interior do Carro de Diego)
    scene bg car with fade
    show guilherme at char_leftmost with dissolve
    show diego at char_rightmost with dissolve

    g "Perdão pelo atraso! Meu despertador não funcionou."
    d "Tranquilo. Hoje vou ter um treino no final da tarde, se quiser pode ir assistir e te dou carona na volta."
    g "Ah, claro."

    jump main_route.scene_7

label ramon_route.scene_8_2:
    ## CENA 8.2: Rota Ramon
    ## CENÁRIO - Campus
    ## PERSONAGENS - Guilherme, Ramon
    scene bg uneb_dcv with fade
    show guilherme serious at char_leftmost
    show ramon serious at char_rightmost
    with dissolve

    show guilherme worried
    g "Eu sei que você não quer conversar, mas podemos sentar um pouco ali. Eu não vou te deixar sozinho."
    $ sum_relationship("ramon", 20)
    narrador "Ramón assentiu e sentamos num banco mais afastado. Ficamos em silêncio por um tempo. Ele está mais calmo, mas continua abatido"
    g "Olha, não quero te pressionar. Só fiquei preocupado com você. O que aconteceu?"
    narrador "Ramón continua em silêncio, olhando pras próprias mãos."
    r "Eu não lembro de tudo. Só de algumas coisas..."
    show ramon sad
    r "Tava voltando pra casa, encontrei umas pessoas e depois comecei a me sentir estranho."
    show guilherme serious
    g "Estranho como?"
    r "Tonto. Minha cabeça tava girando. Acho que colocaram alguma coisa na minha bebida, mas não tenho certeza"
    g "E os machucados?"
    r "Lembro de alguém me segurando. Depois, só alguns flashes.{w=0.2} Quando voltei a mim, tava longe de onde deveria estar."
    g "{=pensamento}\"Se ele foi dopado e agredido, pode ter sido um ataque planejado. Mas quem faria isso? E por quê?\""
    g "Você reconheceu alguém? Lembra de alguma voz, roupa ou lugar?"
    r "Não... Ninguém diferente do normal."
    g "Então talvez seja alguém que frequente o local?"
    show ramon serious
    r "Talvez... Não quero acusar ninguém sem ter certeza."
    narrador "Eu respirei fundo, consigo perceber que o Ramón está genuinamente assustado."
    g "Certo. Não precisamos resolver tudo agora. Mas acho que deveríamos investigar com cuidado."
    r "Você realmente quer se envolver nisso?"
    g "Quero entender o que aconteceu. E não vou deixar você passar por isso sozinho."
    show ramon at smooth_invert_x
    narrador "Ele desviou o olhar de mim, ainda desconfiado, mas parece um pouco mais tranquilo."
    r "Valeu, Guilherme."
    g "{=pensamento}\"As memórias dele tão fragmentadas, mas há uma possibilidade de quem fez isso conhecia o lugar e sabia como circular por lá sem chamar atenção...{w=0.3} Precisamos descobrir quem teria acesso àquele ambiente.\""

    jump main_route.scene_9

label ramon_route.scene_12_2:
    ## SCRIPTS

    transform guilherme_avanca:
        ease 0.4 xalign 0.75

    transform ramon_segura:
        parallel:
            ease 0.25 xoffset -80
        parallel:
            ease 0.15 yoffset -10
            ease 0.15 yoffset 0

    transform guilherme_para:
        ease 0.2 xoffset -35

    transform guilherme_continua:
        ease 0.8 xoffset 60

    ## CENA 12.2: Rota Ramón
    ## CENÁRIO - Corredor de Aulas
    ## PERSONAGENS - Guilherme, Ramón
    scene bg school_corridor with fade
    show guilherme serious at char_leftmost
    show juliano no_glasses_scared at char_rightmost
    with dissolve

    g "Juliano, eu preciso resolver uma coisa antes. Posso te encontrar depois?"
    show juliano no_glasses_serious at char_rightmost
    j "C-claro, vou estar na rádio."

    scene bg uneb_entrance with fade
    show guilherme serious at char_leftmost with dissolve

    narrador "Sai caminhando apressado, quero ver se encontro o Ramón...{w=0.7} Ah, ali está ele!"
    show ramon serious at char_rightmost with dissolve
    g "Ramón! Ainda bem que te encontrei aqui na frente. Eu estava mesmo te procurando"
    show ramon worried
    r "Guilherme? Aconteceu alguma coisa? Você tá com uma cara estranha..."
    g "Ramón, preciso da sua ajuda. Onde você estava quando foi dopado? Se a gente entrar lá escondido, podemos checar as câmeras de segurança."
    r "Tá doido?"
    g "Onde foi?"
    r "Foi numa cafeteria aqui perto, mas..."
    g "Vamos lá!"
    r "Mas entrar escondido? Guilherme, se a gente for pego, a minha reputação na Psicologia vai pro lixo..."
    g "{=pensamento}\"Eu estou muito inquieto, se ele não quiser ir eu descubro sozinho e...\""
    show ramon serious
    r "Mas não posso deixar quem fez isso comigo sair impune. Eu fico de vigia. Seja rápido!"

    scene bg restaurant with fade
    show guilherme serious at char_leftmost
    show ramon serious at char_rightmost
    with dissolve

    narrador "A cafeteria está vazia... a não ser por um funcionário que parece meio entediado..."
    g "Você acha que ele deixa a gente olhar as câmeras?"
    r "Não, esse funcionário é bem estressadinho. Quer vir outra hora?"
    g "Acho que mais tarde vai ficar muito cheio pra gente tentar…"
    r "Verdade. Mas o que podemos fazer agora?"
    g "Você pode distrair ele pra mim?"
    show ramon worried
    r "Posso… Mas o que você vai fazer?"
    g "Você sabe onde está o computador com as imagens da câmera?"

    r "Acho que tem um escritório lá nos fundos, mas deve estar trancado."
    g "Ah, eu me preparei pra isso."
    narrador "Tirei um grampo de cabelo do bolso. Minha mãe não vai sentir falta."
    show ramon smiling
    r "Você vai abrir a fechadura com um grampo? Isso não é coisa de desenho animado?"
    $ sum_relationship("ramon", 20)
    show guilherme smiling
    g "Aprendi assistindo desenho mesmo!"
    hide ramon with dissolve
    show guilherme serious
    narrador "Ramon foi conversar com o funcionário e quando ele deu as costas eu atravessei o salão até a porta dos fundos."


    narrador "O computador pede uma senha… Deve ter escrito em algum lugar…" # Tchau Deus ex machina :(
    narrador "Tem duas gavetas na escrivaninha. Ambas com fechadura mas é por isso que tenho um grampo!"

    menu:
        extend " "
        "Abrir a gaveta da Direita":
            play sound sfx_DrawerOpening
            g "{=pensamento}\"Nossa… Só tem uma caneta aqui. Tem uma figurinha de capivara também. Fofo.\""

            menu:
                "Abrir a gaveta da Esquerda":
                    play sound sfx_DrawerOpening
                    g "{=pensamento}\"Um post-it com 4 dígitos!!! Só pode ser isso. Vamos tentar...{w=0.8} Foi!\""
                    g "{=pensamento}\"Nossa… Está demorando bastante pra ligar! Que computador lento!\""
                    g "{=pensamento}\"Deve estar na pasta de documentos…{w=0.7} Ah sim! Aqui! Pasta do dia que o Ramon veio aqui e…{w=0.7} Ok! É esse o vídeo! Vou acelerar ele.\""

        "Abrir a gaveta da Esquerda":
            play sound sfx_DrawerOpening
            g "{=pensamento}\"Um post-it com 4 dígitos!!! Só pode ser isso. Vamos tentar...{w=0.8} Foi!\""
            g "{=pensamento}\"Nossa… Está demorando bastante pra ligar! Que computador lento!\""
            g "{=pensamento}\"Deve estar na pasta de documentos…{w=0.7} Ah sim! Aqui! Pasta do dia que o Ramon veio aqui e…{w=0.7} Ok! É esse o vídeo! Vou acelerar ele.\""

    show guilherme serious
    g "{=pensamento}\"Tem uma pessoa encapuzada no meio da cafeteria. Que suspeito. Acho que posso seguir ela.{w=1} Foi ela! Está colocando uma substância na bebida do Ramón enquanto ele e os amigos estão distraídos. Mas não dá pra ver o rosto!\""
    show guilherme scared
    g "{=pensamento}\"Vou tentar deixar o vídeo mais lento, acho que vi o capuz se mover em alguns frames...{w=0.6} Tem um cabelo loiro ondulado…{w=0.6} Não! Não pode ser!\""
    g "{=pensamento}\"Aquele rosto por alguns segundos...\""
    g "É o Juliano!"
    g "{=pensamento}\"Acho que falei muito alto. Eu preciso sair daqui.\""
    show ramon worried at char_rightmost
    narrador "O funcionário apareceu na porta super irritado e Ramon logo atrás assustado."
    $ sec_name = "Funcionário"
    sec "Ei! O que você está fazendo aí?!"
    g "Desculpe, eu precisava ver as imagens de segurança!"
    narrador "Falei enquanto desviava dele e saía da sala."
    sec "Onde você pensa que vai? Não pode sair assim!"
    g "E-eu volto depois pra explicar, eu preciso ir!"
    narrador "Ele tentou vir atrás de mim, mas eu corri pra fora da cafeteria. Ramon veio atrás de mim, mas parecia muito aéreo."

    scene bg uneb_entrance with fade
    show guilherme worried at char_leftmost
    show ramon stressed at char_rightmost
    with dissolve

    r "O Juliano?! O garoto da Rádio que vive sendo legal com todo mundo? Por que ele faria uma coisa dessas comigo?!"
    show guilherme serious
    g "Ele estava manipulando todo mundo desde o começo, Ramón! A gente precisa achar ele agora mesmo antes que ele tente algo pior."
    show ramon serious
    r "Vai na frente e procura por ele no pátio ou na Rádio. Eu vou voltar pra explicar o que aconteceu pro funcionário antes que ele chame a polícia."
    narrador "Quando Ramón parou de falar, eu entendi que seria minha deixa para sair."

    show guilherme at guilherme_avanca
    with ease

    narrador "Mas a mão do garoto em meu peito me fez parar."

    show ramon at ramon_segura
    show guilherme at guilherme_para
    with ease

    narrador "Meus lábios se abriram como se eu fosse dizer algo, mas apenas esperei o que ele queria com aquilo. Meus olhos procuraram os dele, que por fim pareceu ter encontrado o caminho da coragem para me olhar de volta."
    show ramon sad
    r "Só...{w=0.2} Toma cuidado, Guilherme. Não quero que você se machuque, você é importante pra mim."
    show guilherme smiling
    narrador "Eu sorri pela surpresa, mas também pela coragem que aquilo me deu. Eu seria cuidado de toda forma, mas considerar que ele se importava mexeu comigo igualmente."
    narrador "Toquei sua mão sobre meu peito como uma resposta de que ficaria tudo bem..."

    hide ramon with dissolve

    show guilherme at guilherme_continua
    with ease

    narrador "Prolongaria o momento, mas não era hora disso. Saí rápido dali em direção aonde poderia encontrar Juliano e pôr um fim nessa história maluca, ter respostas e então consertar as coisas."
    show guilherme serious
    g "{=pensamento}\"Preciso encontrar o Juliano agora! Ele disse que estaria na rádio. Acredito que seja fácil de encontrar no prédio de Comunicação.\""

    scene bg school_corridor with fade
    show guilherme serious at char_leftmost with dissolve
    g "{=pensamento}\"Nossa, todos os corredores aqui são iguais! Acho que a rádio fica naquela porta!\""

    scene bg radio with fade
    show juliano no_glasses_serious at char_rightmost, invert_x with dissolve
    pause 0.6
    show guilherme serious at char_leftmost with dissolve

    g "Juliano!"
    show juliano no_glasses_scared at char_rightmost, smooth_uninvert_x
    j "Guigui! que susto!"
    g "Eu vi as imagens da câmera da cafeteria. Era você quem estava colocando aquilo na bebida do Ramón!"

    jump main_route.scene_13

label ramon_route.scene_14_2:
    ## CENA 14.2: Rota Ramón
    ## CENÁRIO - Rádio Universitária
    ## PERSONAGENS - Guilherme, Juliano, Ramón

    show guilherme serious
    narrador "Fomos interrompidos pelo som da maçaneta. Tinha alguém tentando entrar."

    show juliano no_glasses_stressed
    j "Que merda! Não era pra ninguém aparecer hoje."
    j "Fique quietinho. Eu não quero, mas posso machucar você também!"

    show juliano:
        zoom 0.65
        parallel:
            ease 0.8 char_leftmost
        parallel:
            ease 0.8 xoffset -200

    show guilherme:
        parallel:
            ease 0.6 char_rightmost
        parallel:
            xzoom 1
            pause 0.4
            ease 0.4 xzoom -1

    narrador "Eu engoli em seco e pensei em procurar uma brecha pra sair da sala, mas antes que eu pudesse encontrá-la, Juliano abriu a porta e…"

    show ramon worried behind juliano at char_leftmost, invert_x:
        xoffset -1200
        ease 0.6 xoffset -350

    show juliano at char_leftmost:
        zoom 1
        parallel:
            pause 0.2
            ease 0.4 xoffset -100

    g "Ramón?!"
    j "O que você está fazendo aqui??"

    narrador "Ramón e Juliano começaram a empurrar a porta, Ramón tentando entrar e Juliano tentando fechar a porta."

    r "Guilherme! Vamos! Antes que ele faça com você o que fez com o Jhonatas!"

    show juliano no_glasses_scared
    j "O quê? Como você sabe?"

    show ramon serious
    r "A rádio está ligada, seu idiota!"

    show juliano no_glasses_stressed
    j "Porra!"

    show juliano no_glasses_stressed:
        zoom 0.65
        parallel:
            ease 0.35 xoffset -250

    show ramon serious at invert_x:
        zoom 0.65
        parallel:
            ease 0.45 xalign 0.45
        parallel:
            ease 0.45 xoffset 100

    show guilherme scared

    narrador "Juliano deu um passo pra trás, atônito. Nesse meio tempo, Ramón entrou na sala e me puxou pelo pulso."

    ## CORREDOR

    scene bg school_corridor with fade

    show ramon worried at char_left, invert_x:
        xoffset -120
        ease 0.7 xoffset 0

    show guilherme serious at char_right:
        xoffset -500
        ease 0.7 xoffset 0

    with dissolve

    narrador "Ramón me puxou pra fora da sala e saímos andando rápido pelo corredor."

    show guilherme at char_right, smooth_invert_x
    show ramon serious
    r "Que bom que você está bem, precisamos procurar ajud-"
    narrador "Ele foi interrompido pela voz de Juliano na Rádio."
    j "Gostaram, pessoal? Essa é parte da radionovela que estou escrevendo! Bem retrô, né?"
    r "Há! Não é possível que alguém possa acreditar nisso..."
    show guilherme sad
    g "Ramón..."
    narrador "Tinham algumas pessoas no corredor, e elas pareciam bem convencidas de que foi tudo uma encenação..."

    $ sec_name = "Pessoa 1"
    sec "Nossa, que susto! Achei que era verdade!"
    $ sec_name = "Pessoa 2"
    sec "Já tava toda arrepiada!"
    $ sec_name = "Pessoa 3"
    sec "Esse Juliano é bem criativo, mas achei de mal gosto..."

    show ramon stressed
    r "Que desgraçado!"
    show ramon worried
    r "Mas podemos pedir ajuda, nós temos provas! A polícia pode ajudar a gente e..."
    narrador "Ele parecia a cada momento mais nervoso."
    show ramon worried
    r "Olha, eu só não quero que aconteça nada com você!"
    show ramon flushed
    r "A gente se conhece faz pouco tempo mas você é muito importante pra mim, podemos passar por isso juntos."
    r "Fica comigo, Guilherme."
    show guilherme scared
    narrador "Eu tive um sobressalto, mas antes que pudesse responder a voz de Juliano voltou a soar na rádio."
    j "Ah, esqueci de dizer, essa história que estou escrevendo fala sobre o peso das suas escolhas. O que é importante pra você? Uma aventura amorosa ou proteger os amiguinhos?"
    j "Ainda tô escrevendo, mas o final pode ser bem triste, mas acho que seria desnecessário, né?"
    show guilherme worried
    g "{=pensamento}\"Ele ainda está me ameaçando... Ele não desistiu de fazer mal a quem se aproximar de mim!\""
    g "{=pensamento}\"As pessoas estão acreditando nessa história absurda de radionovela. Não faz sentido nenhum... Ele tem muita lábia...\""


label ramon_route.scene_14_2_1:
    ## DECISÃO

    scene black with fade
    narrador "Eu não estou conseguindo processar o que está acontecendo. Nada faz sentido… Mas preciso tomar uma decisão logo… Eu não tenho dúvidas! A pessoa com quem eu preciso ficar é…"
    
    menu:
        extend " "
        "Ficar com o Juliano":
            jump ramon_route.scene_14_2_2

        "Ficar com o Ramón":
            jump ramon_route.scene_14_2_3


label ramon_route.scene_14_2_2:
    ## ESCOLHA: JULIANO

    scene bg school_corridor with fade
    show ramon worried at char_left, invert_x
    show guilherme serious at char_right, invert_x
    with dissolve

    show guilherme sad
    g "Ramón... Eu não posso ficar com você."
    g "Eu preciso voltar até a rádio."
    show ramon worried
    r "O quê? Não! Por quê você faria isso?"
    g "..."
    show ramon sad
    r "Não... Você não está voltando por causa das ameaças dele, né?"
    g "Ramón, eu-"
    show ramon stressed
    r "Eu não posso permitir! Você não sabe do que ele é capaz!"
    show guilherme serious
    g "Por isso mesmo! Eu não sei o que ele pode fazer se eu não for!"
    show ramon sad
    r "Eu imploro que você não vá! Nós podemos denunciar ele e..."
    g "Você não percebe? Ele consegue manipular todo mundo, quem garante que não conseguiria manipular as autoridades também?"
    r "Você está desistindo muito rápido..."
    g "Eu estou dando uma chance..."
    show ramon serious
    r "Pra ele?"
    show guilherme sad
    g "Pra que as coisas melhorem."
    r "Não é assim que as coisas vão melhorar."
    show guilherme serious at char_right, smooth_uninvert_x
    narrador "Eu dei as costas pra ele. Eu não posso ficar mais tempo ou ele vai me convencer. Não quero que ninguém se machuque por minha causa..."
    r "Essa é a sua escolha?"
    g "Sim."

    ## VOLTA À RÁDIO

    scene bg radio with fade

    show guilherme sad at char_leftmost:
        xoffset -1200
        ease 1.2 xoffset 0
    show juliano no_glasses_smiling at char_rightmost
    with dissolve
    pause 1

    j "Eu sabia que você ia voltar pra mim!"
    g "..."

    jump ramon_route.scene_14_2_end


label ramon_route.scene_14_2_3:
    ## ESCOLHA: RAMÓN

    scene bg school_corridor with fade
    show ramon worried at char_left, invert_x
    show guilherme serious at char_right, invert_x
    with dissolve

    g "Mas podemos tentar, né?"
    show guilherme flushed
    g "Eu quero ficar com você."
    show ramon smiling
    r "Estou do seu lado, vamos resolver isso juntos."
    r "A lábia dele não vai importar quando mostrarmos nossas provas à polícia."
    show guilherme serious
    g "É... Muita gente ouviu a rádio também, mesmo acreditando no negócio da radionovela, acho que podemos ter testemunhas..."
    show guilherme smiling
    g "Vamos?"
    show ramon smiling
    r "Vamos!"

    ## OS DOIS SAEM JUNTOS
    show ramon at char_left:
        pause 0.3
        ease 1.2 xoffset 1500

    show guilherme at smooth_invert_x:
        pause 0.3
        ease 1.2 xoffset 1200

    pause 1.6
    jump ramon_route.scene_14_2_end


label ramon_route.scene_14_2_end:
    ## PONTO DE CONTINUAÇÃO DAS DUAS ESCOLHAS.
    scene black with fade