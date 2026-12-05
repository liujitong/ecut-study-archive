package xyz.mlxkj.tlias.entity;

import java.io.Serializable;
import com.baomidou.mybatisplus.annotation.TableField;
import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;
import com.baomidou.mybatisplus.extension.activerecord.Model;
import java.util.Date;
import lombok.Data;
import lombok.NoArgsConstructor;
import lombok.experimental.Accessors;

/**
 * 学员表(student)实体类
 *
 * @author kancy
 * @since 2025-05-21 10:48:45
 * @description 由 Mybatisplus Code Generator 创建
 */
@Data
@NoArgsConstructor
@Accessors(chain = true)
@TableName("student")
public class Student extends Model<Student> implements Serializable {
    private static final long serialVersionUID = 1L;

    /**
     * ID,主键
     */
    @TableId
	private Integer id;
    /**
     * 姓名
     */
    private String name;
    /**
     * 学号
     */
    private String no;
    /**
     * 性别, 1: 男, 2: 女
     */
    private Integer gender;
    /**
     * 手机号
     */
    private String phone;
    /**
     * 身份证号
     */
    private String idCard;
    /**
     * 是否来自于院校, 1:是, 0:否
     */
    private Integer isCollege;
    /**
     * 联系地址
     */
    private String address;
    /**
     * 最高学历, 1:初中, 2:高中, 3:大专, 4:本科, 5:硕士, 6:博士
     */
    private Integer degree;
    /**
     * 毕业时间
     */
    private Date graduationDate;
    /**
     * 班级ID, 关联班级表ID
     */
    private Integer clazzId;
    /**
     * 违纪次数
     */
    private Integer violationCount;
    /**
     * 违纪扣分
     */
    private Integer violationScore;
    /**
     * 创建时间
     */
    private Date createTime;
    /**
     * 修改时间
     */
    @TableField(update = "now()")
	private Date updateTime;

}