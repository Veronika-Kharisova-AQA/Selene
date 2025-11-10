from pathlib import Path

from selene import browser, by, have, command
from selene.support.shared.jquery_style import s, ss


def test_fill_form():
    browser.open('/automation-practice-form')

    # заполняю поля
    s('#firstName').type('Veronika')
    s('#lastName').type('Kharisova')
    s('#userEmail').type('Veronika@example.com')
    s(by.text('Female')).click()
    s('#userNumber').type('5643782341')


    # ввод даты рождения
    s('#dateOfBirthInput').click()
    s('.react-datepicker__month-select').click().element(by.text('July')).click()
    s('.react-datepicker__year-select').click().element(by.text('2002')).click()
    s('.react-datepicker__day--014:not(.react-datepicker__day--outside-month').click()

    # автозаполнение
    s('#subjectsInput').type('Math').press_enter()

    # выбираю sport
    s('#hobbiesWrapper').element(by.text('Sports')).click()

    # загружаю картинку
    picture = str(Path(__file__).parent.parent.joinpath('resources', 'cat.jpg').resolve())
    s('#uploadPicture').set_value(picture)

    # адрес
    s('#currentAddress').type('Russia, Moscow')

    # выбор страны и города
    s('#state').perform(command.js.scroll_into_view).click()
    s('#react-select-3-input').type('NCR').press_enter()
    s('#city').click()
    s('#react-select-4-input').type('Delhi').press_enter()

    # submit
    s('#submit').click()

    # появление модального окна
    s('#example-modal-sizes-title-lg').should(have.text('Thanks for submitting the form'))

    # проверка значений
    ss('.modal-content table tbody tr td:nth-child(2)').should(have.exact_texts(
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