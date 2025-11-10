from pathlib import Path

from selene import browser, by, have, command


def test_fill_form():
    browser.open('/automation-practice-form')

    # заполняю поля
    browser.element('#firstName').type('Veronika')
    browser.element('#lastName').type('Kharisova')
    browser.element('#userEmail').type('Veronika@example.com')
    browser.element(by.text('Female')).click()
    browser.element('#userNumber').type('5643782341')


    # ввод даты рождения
    browser.element('#dateOfBirthInput').click()
    browser.element('.react-datepicker__month-select').click().element(by.text('July')).click()
    browser.element('.react-datepicker__year-select').click().element(by.text('2002')).click()
    browser.element('.react-datepicker__day--014:not(.react-datepicker__day--outside-month').click()

    # автозаполнение
    browser.element('#subjectsInput').type('Math').press_enter()

    # выбираю sport
    browser.element('#hobbiesWrapper').element(by.text('Sports')).click()

    # загружаю картинку
    picture = str(Path(__file__).parent.parent.joinpath('resources', 'cat.jpg').resolve())
    browser.element('#uploadPicture').set_value(picture)

    # адрес
    browser.element('#currentAddress').type('Russia, Moscow')

    # выбор страны и города
    browser.element('#state').perform(command.js.scroll_into_view).click()
    browser.element('#react-select-3-input').type('NCR').press_enter()
    browser.element('#city').click()
    browser.element('#react-select-4-input').type('Delhi').press_enter()

    # submit
    browser.element('#submit').click()

    # появление модального окна
    browser.element('#example-modal-sizes-title-lg').should(have.text('Thanks for submitting the form'))

    # проверка значений
    browser.all('.modal-content table tbody tr td:nth-child(2)').should(have.exact_texts(
        'Veronika Kharisova',
        'Veronika@example.com',
        'Female',
        '5643782341',
        '14 July,2002',
        'Maths',
        'Sports',
        'cat.jpg',
        'Russia, Moscow',
        'NCR Delhi'
    ))