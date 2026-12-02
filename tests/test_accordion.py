import allure
import pytest
from pages.main_page import MainPage


@allure.feature("Вопросы о важном")
class TestAccordion:

    @pytest.mark.parametrize("question_index", range(8))
    @allure.title("Открывается ответ на вопрос №{question_index}")
    def test_click_question_opens_answer(self, driver, question_index):
        main_page = MainPage(driver).open()

        main_page.click_question(question_index)

        answer = main_page.get_answer_text(question_index)
        assert answer, f"Ответ на вопрос №{question_index} пустой или не открылся"
