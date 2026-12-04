label diego_route.scene_6_3:
    ## CENA 6.3: Rota Diego
    scene bg uneb_entrance with fade
    show guilherme at char_leftmost with dissolve
    
    narrador "Lembrei da carona com o Diego e me despedi do Juliano. Ele ficou meio decepcionado."
    narrador "Consegui chegar no ponto de encontro com cinco minutos de antecedência. Diego já estava lá."

    show diego at char_rightmost with dissolve
    $ sum_relationship("diego", 20)
    d "E aí? Pô, mó pontual!"

    scene bg car with fade
    show guilherme serious at char_leftmost with dissolve
    show diego serious at char_rightmost with dissolve

    narrador "Dentro do carro para casa parecia mais fácil de conversar. Ele comentou sobre o dia e eu precisei sondar sobre o aluno desaparecido."
    d "Ah, eu ouvi falar sim. É uma pena, ele treinava vôlei na quadra."
    g "Ah, você conhece ele?"
    d "Só de vista mesmo. É melhor não ficar de bobeira na rua, posso te dar carona pra ir e voltar."
    show guilherme smiling
    g "Ah, nossa, é muita gentileza."
    show diego smiling
    d "Que nada! Só amanhã que volto mais tarde porque tenho treino, mas pode ir assistir se quiser e a gente volta depois."
    g "Claro! Obrigado."
    d "Mas e como foi hoje?"
    g "Ah, hoje foi bem tranquilo. Tive algumas aulas e conheci dois rapazes interessantes..."
    show diego questioning
    d "Como assim interessantes?"
    g "Ah, gostei de conversar com eles. E são bem atraentes também."
    show diego serious
    d "Hm."
    show guilherme worried
    narrador "Passamos alguns minutos em silêncio. Diego parecia meio incomodado. Será que eu disse algo errado?{w=1} Mas engim, estou chegando em casa."
    show guilherme smiling
    g "Valeu pela carona!"
    show diego smiling
    d "Tranquilo! Amanhã passo aqui pra te buscar."
    g "Valeu, cara!"

    scene black with fade

    narrador "Minha mãe estava me esperando ansiosa pra saber como foi meu primeiro dia.{w=1} Eu omiti o caso do menino desaparecido, claro. Ela ia ficar muito preocupada."

    scene bg house_outside with fade
    show guilherme serious at char_rightmost with dissolve

    narrador "Passei a noite jogando e fui dormir bem tarde, quase não escutei o despertador."

    scene bg car with fade
    show guilherme at char_leftmost with dissolve
    show diego at char_rightmost with dissolve

    g "Perdão pelo atraso! Meu despertador não funcionou."
    d "Tranquilo. Hoje vou ter um treino no final da tarde, se quiser pode ir assistir e te dou carona na volta."
    g "Ah, claro."

    jump main_route.scene_7

label diego_route.scene_8_3:
    ## CENA 8.3: Rota Diego
    scene bg uneb_dcv with fade
    show guilherme serious at char_leftmost
    show ramon serious at char_rightmost
    with dissolve

    g "{=pensamento}\"O Ramón não tá muito pra papo. o Diego me chamou pra encontrar com ele na quadra. Talvez ele possa ajudar."

    scene bg sports_court with fade
    show guilherme serious at char_leftmost with dissolve
    show diego at char_rightmost with dissolve

    $ sum_relationship("diego", 20)
    d "Gui! Que bom que você veio!{w=0.8}{nw}"
    show diego worried
    extend " Ué... Que cara é essa? Aconteceu alguma coisa?"

    g "Encontrei o Ramón. Ele tava todo machucado e parecia completamente perdido."
    d "Ramón? Um dos caras que você conheceu?"
    g "Sim. Tentei conversar com ele, mas ele ficou agressivo. Disse que não era da minha conta."
    d "Caramba. Ele não precisava te tratar assim. Você sabe o que pode ter acontecido?"
    g "Não. Ele parecia não se lembrar direito do que aconteceu. Acho que pode ser sido dopado ou algo assim."
    narrador "Notei que o diego ficou muito mais sério depois que eu disse isso."
    show diego serious
    d "Isso é sério. Você devia tomar cuidado também. Se alguém fez isso com ele, não dá pra saber até onde essa pessoa pode ir."
    g "Eu sei. Mas não consigo simplesmente ignorar."
    d "Então não vai investigar sozinho. Posso te ajudar."
    g "Tem certeza? Não quero te colocar em perigo."
    d "Pode deixar. Não vou deixar você sair por aí bancando o detetive e acabar apanhando também."
    g "Tá bom. Mas precisamos pensar antes de fazer qualquer coisa."
    d "Combinado. Primeiro, vamos descobrir o que realmente aconteceu."
    g "{=pensamento}\"Diego pode não ter todas as respostas, mas pelo menos tá disposto a me ajudar. Talvez seja melhor investigar acompanhado.\""

    jump main_route.scene_9

label diego_route.scene_12_3:
    ## CENA 12.3: Rota Diego
    ## CENÁRIO - Corredor de Aulas, Campus, Quadra
    ## PERSONAGENS - Guilherme, Diego
    scene bg school_corridor with fade
    show guilherme serious at char_leftmost
    show juliano no_glasses_scared at char_rightmost
    with dissolve

    g "Juliano, eu preciso resolver uma coisa antes. Posso te encontrar depois?"
    show juliano no_glasses_serious
    j "C-claro, vou estar na rádio."

    scene bg uneb_entrance with fade
    show guilherme serious at char_leftmost with dissolve

    g "{=pensamento}\"Acho que posso começar do início. A quadra. Diego pode estar lá. Hoje ele tem treino. Acho que ele pode ter alguma informação importante.\""

    scene bg sports_court with fade
    show guilherme serious at char_leftmost with dissolve

    g "{=pensamento}\"Hmmm, ele não tá aqui.\""

    show diego serious at char_rightmost with dissolve
    $ sum_relationship("diego", 20)
    d "Gui? O treino já acabou, você chegou tarde hoje..."
    g "Diego! O garoto que desapareceu foi visto pela última vez aqui na quadra, não foi?"
    show diego questioning
    d "Pelo que disseram, sim... Por quê?"
    g "Me ajuda a investigar?"
    show diego serious
    d "Eu não sei se é uma boa ideia, mas não vou te deixar fazer nada sozinho com esse maluco à solta. Fica atrás de mim."
    narrador "Entramos na área dos vestiários e vasculhamos tudo. Perto de um dos armários eu vi algo brilhando no chão perto de uma mancha escura"
    g "Diego, olha isso... Uma mancha de sangue recente e um botão de roupa colorido caído."
    show diego worried
    d "Sangue?! Quem deixaria isso aqui?"
    show guilherme scared
    g "Espera... Eu conheço esse botão... É do casaco espalhafatoso do Juliano! Ele usava essa roupa no primeiro dia que nos conhecemos."
    d "O Juliano?! Aquele cara gente fina da rádio? Ele tá metido nisso?"
    show guilherme serious
    g "Não, calma! Não dá pra ter certeza só pelo botão... Vou lá falar com ele."
    show diego serious
    d "Calma, espera só eu fechar o vestiário."
    g "Eu vou na frente!"

    scene bg uneb_entrance with fade
    show guilherme serious at char_leftmost with dissolve

    g "{=pensamento}\"Imagino que a Rádio fique no prédio de Comunicação.\""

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
    g "Você está com aquele seu casaco?"
    show juliano no_glasses_serious
    j "Hmmm… Qual deles? Tenho alguns."
    g "Ah, aquele que você tava usando quando nos conhecemos, lembra?"
    j "Ah, sim! tá ali naquela cadeira. Quer emprestado?"
    g "{=pensamento}\"Eu não acho legal mentir… Mas ele me deu a oportunidade perfeita.\""
    g "Sim, posso dar uma olhada nele?"
    show juliano no_glasses_scared
    j "Claro… E, bem… sabe… Ainda tô bem assustado com aquelas mensagens que te contei."
    g "Eu imagino… Te mandaram mais alguma coisa?"
    show guilherme worried
    narrador "Falei enquanto me aproximava da cadeira e pegava o casaco… Eu estava tremendo um pouco. Que nervosismo é esse?"
    j "Sim. Você quer ver?"
    narrador "Eu virei o casaco e tinha um botão faltando… E um resquício de uma mancha avermelhada muito pequena… Meu coração acelerou muito… Pode ser um mal-entendido mesmo assim…"
    g "Juliano pegou o celular dele em cima da bancada. Eu ainda estava segurando o casaco e senti algo em um de seus bolsos. Tinha um formato retangular…"
    show juliano no_glasses_serious at char_rightmost, smooth_invert_x
    j "Espera um momento que vou te mostrar as últimas mensagens."
    narrador "Ele estava de costas e eu peguei o objeto de dentro do bolso do casaco...{w=0.8} Outro celular. Ele tem dois?"
    narrador "Quando pensei em avisar que ele tinha esquecido ali a tela ligou com uma notificação.{w=0.5} A tela tinha outra pessoa...{w=0.5} Jhonatas?!”"
    show juliano no_glasses_stressed at char_rightmost, smooth_uninvert_x
    narrador "Eu fiquei muito nervoso e não percebi quando Juliano puxou o celular da minha mão com muita força. Ele estava com uma expressão assustadora. Algumas peças começaram a se juntar na minha mente..."

    jump main_route.scene_13

label diego_route.scene_14_1:
    ## CENA 14.1: Rota Diego
    ## CENÁRIO - Rádio Universitária
    ## PERSONAGENS - Guilherme, Juliano, Diego

    show diego angry at char_leftmost, invert_x:
        xoffset -1200

    narrador "Ouvi um estrondo. A porta da Sala da Rádio foi arrombada."

    show diego angry at char_left:
        ease 0.8 xoffset 0

    $ renpy.pause(0.4, True)

    show guilherme scared:
        parallel:
            ease 0.3 xoffset -50
        parallel:
            ease 0.15 yoffset -10
            ease 0.15 yoffset 0

    g "Diego!"

    d "Dá pra ouvir tudo lá fora! Acabou pra você!"
    show diego flushed at char_left, smooth_invert_x
    d "Guilherme... eu sei que passei anos me afastando de você, mas era porque eu não sabia lidar com o que sentia por você desde quando a gente era criança{cps=4}...{/cps}"
    d "Eu te amo! E eu não vou deixar {b}NINGUÉM{/b} te machucar!"
    show guilherme scared
    narrador "O quê?! Eu nem consegui reagir ao que ele disse. Estou em choque com toda a situação."
    show juliano no_glasses_stressed
    j "Espero que você não dê ouvidos a ele. Você sabe muito bem do que sou capaz."
    show guilherme serious
    show diego serious
    narrador "Juliano pegou o microfone olhando fixamente pra mim. Eu vi as luzes piscando, mas não tinha notado que estava gravando tudo…"
    show juliano no_glasses_smiling
    j "Que oportuno..."
    narrador "Juliano aproximou o microfone da boca com um sorriso de deboche. Ele voltou a ser solar por alguns segundos."
    j "Gostaram, pessoal? Essa é parte da radionovela que estou escrevendo! Bem retrô, né?"
    show guilherme worried
    narrador "E então ele desligou o microfone… Ele é louco!"
    show diego angry at smooth_uninvert_x:
        ease 0.35 xoffset 60

    d "Seu desgraçado!!!"
    show diego angry at char_left:
        ease 0.35 xoffset 0
    narrador "Quando Diego fez menção de ir pra cima dele, Juliano tirou um estilete do bolso e ficamos paralisados."
    show diego worried at char_left:
        ease 0.2 xoffset -30

    j "Eu posso fazer todos acreditarem que foi um acidente."
    d "Guilherme, vamos embora daqui. Podemos denunciar ele juntos e…"
    show juliano no_glasses_stressed
    j "Patético. Vamos lá, Guilherme! Escolha. Mas lembra bem do que eu te falei: se você não me escolher... a vida desses dois nunca mais vai ser segura!"


label diego_route.scene_14_1_1:
    ## DECISÃO

    scene black with fade

    narrador "Eu não estou conseguindo processar o que está acontecendo. Nada faz sentido… Mas preciso tomar uma decisão logo… Eu não tenho dúvidas! A pessoa com quem eu preciso ficar é…"

    menu:
        extend " "

        "Ficar com o Juliano":
            jump diego_route.scene_14_1_2

        "Ficar com o Diego":
            jump diego_route.scene_14_1_3


label diego_route.scene_14_1_2:
    ## CENA 14.1.2: ESCOLHA JULIANO
    ## CENÁRIO - Sala da Rádio
    ## PERSONAGENS - Guilherme, Juliano, Diego

    scene bg radio with fade

    show juliano no_glasses_stressed at char_rightmost:
        xoffset 250
        ease 0.6 xoffset 0

    show guilherme worried at char_leftmost:
        xoffset -250
        ease 0.6 xoffset 0

    show diego worried at char_left, invert_x:
        xoffset -250
        ease 0.6 xoffset 0

    with dissolve

    show guilherme sad

    g "{=pensamento}\"Eu não posso colocar o Diego em perigo…\""
    g "Tudo bem, Juliano... Eu fico com você. Mas deixa ele em paz!"

    d "Você não pode estar falando sério, Guilherme! Ele é um perigo pra você!"

    show juliano no_glasses_stressed at char_rightmost:
        ease 0.3 xoffset -40

    j "Já ouviu ele! Rua! O Guilherme é MEU!"
    g "Vai embora, por favor!"
    show diego worried
    d "Você não pode tá falando sério… Você tá se escutando?"
    g "Sim. Eu quero ficar com ele."
    show diego worried at char_left:
        ease 0.3 xoffset 25
    d "Como assim, cara? Você ouviu tudo que ele disse? Você deve tá confuso…"
    show juliano no_glasses_stressed
    j "Eu não quero ter que repetir…"
    show juliano no_glasses_stressed at char_rightmost:
        parallel:
            ease 0.2 xoffset -30
        parallel:
            ease 0.15 yoffset 15
            ease 0.15 yoffset 0

    narrador "Juliano mostrou o estilete novamente. Mas Diego não pareceu se importar. Ele parecia profundamente machucado…"

    show diego worried at char_left:
        parallel:
            ease 1.3 char_out_of_screen

    narrador "Ele saiu da sala dizendo que ia procurar ajuda. Mas não acho que alguém vá acreditar nele… Juliano criou uma persona muito querida no campus… Agora sou seu cúmplice…"

    show diego at char_out_of_screen
    hide diego with dissolve

    show juliano no_glasses_smiling
    j "Você fez a escolha certa! Seus amiguinhos vão ficar bem se você ficar comigo."

    jump diego_route.scene_14_1_end


label diego_route.scene_14_1_3:
    ## CENA 14.1.3: ESCOLHA DIEGO
    ## CENÁRIO - Sala da Rádio
    ## PERSONAGENS - Guilherme, Juliano, Diego

    scene bg radio with fade

    show juliano no_glasses_stressed at char_rightmost:
        xoffset 250
        ease 0.6 xoffset 0

    show guilherme worried at char_leftmost:
        xoffset -250
        ease 0.6 xoffset 0

    show diego worried at char_left, invert_x:
        xoffset -250
        ease 0.6 xoffset 0

    with dissolve

    g "{=pensamento}\"Tem que ter outro jeito. Ele não pode sair impune assim… Ninguém vai acreditar em mim, mas temos que tentar!\""
    show guilherme angry
    g "Eu nunca ficaria com você, Juliano!"
    g "O Diego sempre foi a minha escolha. Você não tem como ficar entre nós!"
    show guilherme scared
    show juliano no_glasses_stressed at char_rightmost:
        ease 0.25 xoffset -180

    narrador "Juliano ficou possesso. Ele veio pra cima de nós com o estilete, mas o Diego empurrou ele antes que se aproximasse de mim."

    show diego angry at char_left:
        parallel:
            ease 0.25 xoffset 300
        parallel:
            ease 0.15 yoffset -20
            ease 0.15 yoffset 0
        
    pause 0.1
    
    show juliano no_glasses_scared at char_rightmost:
        parallel:
            ease 0.35 xoffset 180
        parallel:
            ease 0.08 yoffset -30
            ease 0.35 yoffset 220
    with hpunch

    narrador "Juliano caiu no chão derrubando o estilete e Diego se curvou de dor, acho que Juliano conseguiu o atingir."

    show diego worried at char_left:
        parallel:
            ease 0.2 yoffset 35
        parallel:
            ease 0.2 xoffset 20

    show guilherme scared at char_leftmost:
        parallel:
            ease 0.2 yoffset 25
        parallel:
            ease 0.2 xoffset 15

    narrador "Eu tive que pensar rápido. Peguei o estilete do chão e fui checar o Diego."
    g "Diego! Você está bem?"

    show guilherme at char_leftmost:
        ease 0.2 yoffset 0

    show diego serious at char_left:
        ease 0.2 yoffset 20

    d "Sim… Foi um corte pequeno, vamos sair daqui!"

    show juliano no_glasses_scared at char_rightmost:
        parallel:
            ease 0.4 xoffset 300
        parallel:
            ease 0.4 yoffset 0

    j "{=grito}Socorro!!! Esse garoto está com um estilete!!!"

    show guilherme serious at char_leftmost
    show guilherme serious:
        xzoom 1
        parallel:
            pause 0.05
            ease 0.4 char_right
        parallel:
            pause 0.2
            ease 0.4 xzoom -1

    show diego serious at char_left
    show diego serious:
        xzoom -1
        parallel:
            ease 0.4 char_rightmost
        parallel:
            pause 0.1
            ease 0.4 xzoom 1

    show juliano no_glasses_scared at char_rightmost
    show juliano no_glasses_scared:
        parallel:
            ease 0.7 char_leftmost
        parallel:
            ease 0.7 xoffset 0

    narrador "Eu olhei incrédulo pro Juliano, ele estava indo em direção à porta pra fingir que o culpado era… Eu!"

    show diego serious:
        zoom 0.65
        xzoom 1
        parallel:
            ease 0.45 char_leftmost
        parallel:
            ease 0.45 xoffset -270
        parallel:
            ease 0.2 yoffset 0
        parallel:
            pause 0.2
            ease 0.3 xzoom -1

    show juliano:
        zoom 0.65
        pause 0.1
        ease 0.45 char_left
    
    pause 0.3
    with hpunch

    narrador "Diego parou na entrada da porta, super sério, com um olhar apavorante…"
    d "É melhor você não dar mais nenhum passo."

    show juliano no_glasses_stressed

    j "Sai da minh-"

    show diego angry:
        parallel:
            ease 0.1 yoffset -25
            ease 0.15 yoffset 0

    d "{=grito}EU DISSE NEM MAIS UM PASSO!"

    d "Eu e o Guilherme vamos sair daqui e você vai ficar quietinho e não vai se aproximar de nenhum de nós."

    show juliano no_glasses_stressed
    j "Você sabe com quem está falando?"
    show guilherme angry
    g "Você se vale muito do seu carisma, não é? De enganar a todos sendo fingido. Mas não vai funcionar comigo. Eu não vou ficar com você!"
    show diego serious
    d "Acabou, Juliano. Eu não vou sossegar até você pagar pelo que fez."
    show juliano no_glasses_smiling
    j "Quem vai acreditar em você?"
    show diego angry
    d "A polícia."

    jump diego_route.scene_14_1_end


label diego_route.scene_14_1_end:
    ## PONTO DE CONTINUAÇÃO DAS DUAS ESCOLHAS.

    scene black with fade