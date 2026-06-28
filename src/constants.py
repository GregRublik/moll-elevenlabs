PAUSE_BETWEEN_CALLS = 3600 # в секундах 3600 - 1ч

class BitrixSudozvonConstants:
    entity_type_id = 1150

    stage_id = "stage_id" # первая стадия - "DT1150_170:NEW"
    date_application = "ufCrm155_1763362573"  # дата заявления
    sposob = "ufCrm155_1782542084670" # Как подавали заявление
    application_type = "ufCrm155_1769159279834" # Заявление
    what_ask = "ufCrm155_1763362467" # цель звонка
    # ishod_variant = "Берем из константы"
    fio = "ufCrm155_1769151712362" # фио ответчика
    court_name = "ufCrm155_1768460632580"  # название суда
    address = "ufCrm155_1768460678863"  # адрес ответчика (адрес регистрации должника)
    delo_num = "ufCrm155_1763362615"  # номер дела
    uid = "ufCrm155_1763362631" # uid заявления

    phone = "ufCrm155_1763364074" # номер телефона куда звонить

    conversation_id = "ufCrm155_1782630921152" # id обсуждения
    counter = "ufCrm155_1782631398933" # счетчик количества попыток звонков
