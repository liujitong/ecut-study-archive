package xyz.mlxkj.tlias.pojo;

import java.util.List;

public class PageResult {
        private Long total; //总记录数
        private List rows; //当前页数据列表


        public PageResult() {
        }

        public PageResult(Long total, List rows) {
                this.total = total;
                this.rows = rows;
        }

        /**
         * 获取
         * @return total
         */
        public Long getTotal() {
                return total;
        }

        /**
         * 设置
         * @param total
         */
        public void setTotal(Long total) {
                this.total = total;
        }

        /**
         * 获取
         * @return rows
         */
        public List getRows() {
                return rows;
        }

        /**
         * 设置
         * @param rows
         */
        public void setRows(List rows) {
                this.rows = rows;
        }

        public String toString() {
                return "PageResult{total = " + total + ", rows = " + rows + "}";
        }
}