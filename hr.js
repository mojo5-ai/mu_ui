const convertCanvas = async (canvasElement) => {
  if (!canvasElement) {
    console.error("Canvas element not found");
    return;
  }
  console.log("canvasElement:", canvasElement); // 调试信息
  // 延迟执行以确保 canvas 渲染完成
  await new Promise((resolve) => setTimeout(resolve, 2000));
  const canvas = await html2canvas(canvasElement);
  canvas.getContext("2d", { willReadFrequently: true });
  const imgData = canvas.toDataURL("image/png");
  console.log("Base64 Image Data:", imgData); // 调试信息
  return imgData;
};

// 获取简历详情
const getResumeDetail = () => {
  return new Promise((resolve, reject) => {
    const details = document.querySelector(".resume_detail_content");
    // 获取头像
    const avatar = details
      .querySelector(".avator_img")
      .querySelector(".avator_img_unprint").src;
    // 获取姓名
    const name = details
      .querySelector(".resume_detail_info")
      .querySelector(".user_name")
      .querySelector(".user_name_content").innerHTML;
    // 获取年龄
    const age = details
      .querySelector(".resume_detail_info")
      .querySelector(".person_info").firstChild.innerHTML;
    // 获取工作年限
    const workYears = details
      .querySelector(".resume_detail_info")
      .querySelectorAll(".info_item")[1].innerHTML;
    // 获取居住地
    const address = details
      .querySelector(".resume_detail_info")
      .querySelector(".living_info").firstChild.innerHTML;
    // 获取籍贯
    let nativePlace = "";
    // 获取政治面貌
    let politicalStatus = "";
    if (
      document
        .querySelector(".resume_detail_info")
        ?.querySelector(".person_info")
        ?.querySelectorAll(".info_item").length === 5
    ) {
      const temp = document
        .querySelector(".resume_detail_info")
        ?.querySelector(".person_info")
        ?.querySelectorAll(".info_item")[3].innerHTML;
      if (temp.includes("户口")) {
        nativePlace = temp.trim().split("·")[1];
      } else {
        politicalStatus = temp;
      }
    }
    if (
      document
        .querySelector(".resume_detail_info")
        ?.querySelector(".person_info")
        ?.querySelectorAll(".info_item").length === 6
    ) {
      nativePlace = document
        .querySelector(".resume_detail_info")
        ?.querySelector(".person_info")
        ?.querySelectorAll(".info_item")[3]
        .innerHTML.trim()
        .split("·")[1];
      politicalStatus = document
        .querySelector(".resume_detail_info")
        ?.querySelector(".person_info")
        ?.querySelectorAll(".info_item")[4].innerHTML;
    }
    // 获取邮箱
    const email = details
      ?.querySelector(".user_email")
      ?.querySelector("span")?.innerHTML;
    // 获取学历
    const education = document
      .querySelector(".highest_edu")
      .querySelectorAll(".info_item")[2]
      .querySelector(".content").innerHTML;
    // 获取毕业院校
    const school = document
      .querySelector(".highest_edu")
      .querySelectorAll(".info_item")[0]
      .querySelector(".content").firstChild.innerHTML;
    // 获取专业
    const major = document
      .querySelector(".highest_edu")
      .querySelectorAll(".info_item")[1]
      .querySelector(".content").innerHTML;
    // 获取毕业时间
    const graduationTime = document
      .querySelector(".eh_resume_detail_education_exp_wrap")
      ?.querySelector(".edcation_exp_item")
      ?.querySelector(".school_timerange")?.children[2]?.innerHTML;
    // 获取工作经历
    const workExperienceDoms = document.querySelectorAll(".workExp_item");
    const exp = [];
    for (let index = 0; index < workExperienceDoms.length; index++) {
      const i = workExperienceDoms[index];
      const company = i
        ?.querySelector(".company_info_content")
        ?.querySelector(".detail_top")
        ?.querySelector(".c_name")?.innerHTML;
      const position = i
        ?.querySelector(".company_info_content")
        ?.querySelector(".detail_top")?.children[1].innerHTML;
      const content = i?.querySelector(".work_content")?.children[0].innerText;
      let time = "";
      if (index === 0) {
        time =
            document.querySelector(".workExp_item")?.querySelector(".living_info")
                ?.children[0]?.innerHTML ||
            document
                .querySelector(".workExp_item")
                ?.querySelector(".work_timerange")?.children[0]?.innerHTML;
      } else {
        time = i
          ?.querySelector(".company_info_content")
          ?.querySelector(".work_timerange")?.children[0].innerHTML;
      }
      exp.push({
        company,
        position,
        content,
        employDateRange: time,
      });
    }
    // 获取项目经验
    const projectExperienceDoms =
      document.querySelectorAll(".project_exp_item");
    const project = [];
    for (let index = 0; index < projectExperienceDoms.length; index++) {
      const i = projectExperienceDoms[index];
      const projectName = i
        ?.querySelector(".project_info")
        ?.querySelector(".project_company_name")
        ?.querySelector(".project_name")?.innerText;
      const projectContent = i
        ?.querySelector(".project_description")
        ?.querySelector(".description_content")?.children[0].innerText;
      const projectTime = i
        ?.querySelector(".project_info")
        ?.querySelector(".time_range")?.innerText;
      project.push({
        projectName,
        content: projectContent,
        projectDateRange: projectTime,
      });
    }
    // 获取求职意向
    const jobIntentionArr = [];
    const jobIntention = document.querySelectorAll(".job_intention_item");
    if (jobIntention.length) {
      for (let index = 0; index < jobIntention.length; index++) {
        const i = jobIntention[index];
        const jobIntentionName = i
          ?.querySelector(".job_intention_name")
          ?.querySelector(".job_name")?.innerText;
        jobIntentionArr.push(jobIntentionName);
      }
    }
    // 获取电话
    const phoneNum = document
      .querySelector(".phone_wrap")
      ?.children[0].querySelector("div").innerHTML;
    // 获取个人优势
    const advantage = document
      .querySelector(".eh_resume_detail_per_advantage_wrap")
      ?.querySelector(".advantage_content")?.children[0]?.innerText;
    resolve({
      channel: "51job",
      avatar,
      name,
      age: Number(age.replace("岁", "")),
      workYear: workYears,
      email,
      diploma: education,
      university: school,
      major,
      phone: Number(phoneNum),
      workExperiences: exp,
      projectExperiences: project,
      candidateInfoExtDTO: {
        birthplace: nativePlace,
        politicalStatus: politicalStatus,
        residence: address,
        graduationTime: graduationTime,
        selfEvaluation: advantage,
        jobIntention: jobIntentionArr,
      },
    });
  });
};
const handleResumeDetails = (res, res1, v) => {
  chrome.runtime.sendMessage({
    type: "postResume",
    payload: res1 ? { ...res, resumeFiles: res1 } : res,
    loopStatus: v,
  });
};
// 获取附件简历
const getAttachmentResume = () => {
  // 添加超时控制
  const TIMEOUT_DURATION = 30000; // 30秒超时
  const BATCH_SIZE = 5; // 每批处理的canvas数量

  const waitForCanvasDom = (callback) => {
    return new Promise((resolve, reject) => {
      let timeoutId;

      const checkDom = () => {
        const attachmentDialog = document.querySelector(
          ".el-dialog__wrapper.eh_att_resume_dialog"
        );

        if (attachmentDialog) {
          const attachmentContent = attachmentDialog.querySelector(".el-dialog__body");
          const canvasDom = attachmentContent
            .querySelector("#print")
            ?.querySelectorAll("canvas");

          if (canvasDom?.length > 0) {
            clearTimeout(timeoutId);
            callback(canvasDom);
            resolve();
          } else {
            requestAnimationFrame(checkDom);
          }
        } else {
          requestAnimationFrame(checkDom);
        }
      };

      // 设置超时
      timeoutId = setTimeout(() => {
        reject(new Error("获取Canvas超时"));
      }, TIMEOUT_DURATION);

      checkDom();
    });
  };

  // 分批处理canvas
  const processBatch = async (canvasList, startIndex) => {
    const batch = Array.from(canvasList).slice(
      startIndex,
      startIndex + BATCH_SIZE
    );

    const batchResults = await Promise.all(
      batch.map(async (canvas, index) => {
        try {
          const blob = await convertCanvas(canvas);
          return {
            seq: startIndex + index + 1,
            blob
          };
        } catch (err) {
          console.error(`处理第 ${startIndex + index + 1} 个canvas失败:`, err);
          return null;
        }
      })
    );

    return batchResults.filter(result => result !== null);
  };

  return new Promise(async (resolve, reject) => {
    try {
      // 添加loading提示
      const loadingEl = document.createElement('div');
      loadingEl.innerHTML = '正在处理简历，请稍候...';
      loadingEl.style.cssText = 'position:fixed;top:50%;left:50%;transform:translate(-50%,-50%);z-index:9999;background:rgba(0,0,0,0.7);color:#fff;padding:10px 20px;border-radius:4px;';
      document.body.appendChild(loadingEl);

      await waitForCanvasDom(async (canvasDom) => {
        const results = [];
        const totalCanvas = canvasDom.length;

        // 分批处理
        for (let i = 0; i < totalCanvas; i += BATCH_SIZE) {
          const batchResults = await processBatch(canvasDom, i);
          results.push(...batchResults);

          // 更新进度
          loadingEl.innerHTML = `正在处理简历 ${Math.min(i + BATCH_SIZE, totalCanvas)}/${totalCanvas}...`;
        }

        document.body.removeChild(loadingEl);
        resolve(results);
      });
    } catch (error) {
      document.body.removeChild(loadingEl);
      reject(error);
    }
  });
};
const clickListItemAndFetchDetails = (v) => {
  const details = document.querySelector(".resume_detail_content");
  // 获取电话的弹窗button，模拟点击
  let phoneButton = null;
  const popover__reference = details.querySelectorAll(
    ".el-popover__reference-wrapper"
  );
  for (let i = 0; i < popover__reference.length; i++) {
    if (popover__reference[i].querySelector(".btn_phone")) {
      phoneButton = popover__reference[i].querySelector(".btn_phone");
      break;
    }
  }
  phoneButton && phoneButton.click();
  const attachment = document
    .querySelector(".type_list")
    .querySelectorAll(".type_item");
  if (attachment.length > 1) {
    const el = Array.from(attachment).find(
      (i) => i.querySelector(".type_name").innerText === "附件人才信息"
    );
    if (el) {
      el.click();
    } else {
      requestAnimationFrame(() =>
        getResumeDetail().then((res) => handleResumeDetails(res, null, v))
      );
    }
  } else {
    requestAnimationFrame(() =>
      getResumeDetail().then((res) => handleResumeDetails(res, null, v))
    );
  }
  requestAnimationFrame(() => {
    getAttachmentResume().then((res1) => {
      getResumeDetail().then((res2) => handleResumeDetails(res2, res1, v));
    });
  });
};


const initBtn = () => {
  const btnEle = document.createElement("button");
  btnEle.style =
    "position:absolute;top:18px;left:50%;margin:0;background:#f7661e;outline:none;box-sizing:border-box;border:none;border-radius:6px;padding: 6px;color:#fff;font-size:14px;cursor:pointer"
  btnEle.textContent = "获取简历信息"
  btnEle.className = 'mu-group-51job-get-resume-btn'
  btnEle.addEventListener("click", () => clickListItemAndFetchDetails(false))
  return btnEle
}

const injectScript = () => {
  if (document.querySelector(".resume_main_wrap")) {
    const btnEle = document.querySelector('.mu-group-51job-get-resume-btn')
    if (!btnEle) {
      console.log(document.querySelector('.resume_main_wrap'))
      let container = document.querySelector(".resume_main_wrap");
      container.appendChild(initBtn());
    }
  } else {
    requestAnimationFrame(injectScript);
  }
};

injectScript();

const channel = new BroadcastChannel("MuGroup-51job");

channel.addEventListener("message", (event) => {
  if (event.data.action === "getResume") {
    clickListItemAndFetchDetails(true);
  }
})
