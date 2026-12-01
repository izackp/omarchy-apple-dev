//
//  CDSubject+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import ".CDSubject+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface CDSubject (CoreDataProperties)

+ (NSFetchRequest<CDSubject *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nonatomic) BOOL absent;
@property (nullable, nonatomic, copy) NSString *accessId;
@property (nullable, nonatomic, copy) NSString *addedBy;
@property (nonatomic) int32_t apCreditCents;
@property (nullable, nonatomic, copy) NSString *clientMarker;
@property (nullable, nonatomic, copy) NSString *coach;
@property (nullable, nonatomic, copy) NSDate *createdAt;
@property (nullable, nonatomic, copy) NSString *department;
@property (nullable, nonatomic, copy) NSString *division;
@property (nullable, nonatomic, copy) NSString *email;
@property (nullable, nonatomic, copy) NSString *email2;
@property (nullable, nonatomic, copy) NSString *email3;
@property (nullable, nonatomic, copy) NSString *event;
@property (nullable, nonatomic, copy) NSString *firstName;
@property (nullable, nonatomic, copy) NSString *grade;
@property (nonatomic) BOOL hasAdvancePay;
@property (nonatomic) BOOL hidden;
@property (nullable, nonatomic, copy) NSString *homeRoom;
@property (nullable, nonatomic, copy) NSString *identifier;
@property (nullable, nonatomic, copy) NSString *instructor;
@property (nonatomic) BOOL isDirty;
@property (nullable, nonatomic, copy) NSString *jobId;
@property (nullable, nonatomic, copy) NSString *lastName;
@property (nullable, nonatomic, copy) NSString *lastUploadError;
@property (nullable, nonatomic, copy) NSString *league;
@property (nonatomic) int32_t numPhotosToUpload;
@property (nullable, nonatomic, copy) NSString *organization;
@property (nullable, nonatomic, copy) NSString *other;
@property (nullable, nonatomic, copy) NSString *other2;
@property (nullable, nonatomic, copy) NSString *other3;
@property (nullable, nonatomic, copy) NSNumber *period;
@property (nullable, nonatomic, copy) NSString *phone;
@property (nullable, nonatomic, copy) NSString *position;
@property (nullable, nonatomic, copy) NSString *school;
@property (nullable, nonatomic, copy) NSDate *sessionEnd;
@property (nullable, nonatomic, copy) NSString *sessionPhotoFileName;
@property (nullable, nonatomic, copy) NSString *sessionPhotoUrl;
@property (nullable, nonatomic, copy) NSDate *sessionStart;
@property (nonatomic) int64_t sizePhotosToUpload;
@property (nullable, nonatomic, copy) NSString *sportType;
@property (nullable, nonatomic, copy) NSString *studentId;
@property (nullable, nonatomic, copy) NSString *subjectId;
@property (nullable, nonatomic, copy) NSString *teacher;
@property (nullable, nonatomic, copy) NSString *teacherName;
@property (nullable, nonatomic, copy) NSString *team;
@property (nullable, nonatomic, copy) NSString *track;
@property (nullable, nonatomic, copy) NSDate *updatedAt;
@property (nonatomic) BOOL uploadIndividually;
@property (nullable, nonatomic, retain) CDLocalImage *cachedPhoto;
@property (nullable, nonatomic, retain) JobCapture *job;
@property (nullable, nonatomic, retain) JobCapture *jobAsLocal;
@property (nullable, nonatomic, retain) CDMovedImage *movedImage;

@end

NS_ASSUME_NONNULL_END
