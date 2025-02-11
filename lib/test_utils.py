from unittest import TestCase
from pyspark.sql import SparkSession
from lib.utils import load_csv_df ,get_spark_app_config ,count_by_country

class UtilsTestCase(TestCase):

    @classmethod
    def setUpClass(cls) -> None:
        cls.spark= SparkSession.builder.master("local[3]").appName("SparkTestCase").getOrCreate()

    def test_datafile_loading(self):
        sample_df = load_csv_df(self.spark,"../data/sample_data.csv")
        result_count = sample_df.count()
        self.assertEqual(result_count , 20, "Record count should be 20")

    def test_grouped_count(self):
        sample_df = load_csv_df(self.spark, "../data/sample_data.csv")
        count_list = count_by_country(sample_df).collect()
        count_dict = dict()
        for row in count_list:
            count_dict[row("Location")] =  row("count")


        #self.assertEqual(count_dict["Chicago"],5,"Chicago count should be 5")
