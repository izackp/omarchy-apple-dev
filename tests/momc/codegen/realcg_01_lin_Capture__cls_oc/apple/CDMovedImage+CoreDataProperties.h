//
//  CDMovedImage+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import ".CDMovedImage+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface CDMovedImage (CoreDataProperties)

+ (NSFetchRequest<CDMovedImage *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSString *filePath;
@property (nullable, nonatomic, copy) NSString *jobId;
@property (nullable, nonatomic, copy) NSString *lastUploadError;
@property (nullable, nonatomic, copy) NSString *sourceSubjectId;
@property (nullable, nonatomic, copy) NSString *targetSubjectId;
@property (nullable, nonatomic, copy) NSString *url;
@property (nullable, nonatomic, retain) JobCapture *job;
@property (nullable, nonatomic, retain) CDSubject *subject;

@end

NS_ASSUME_NONNULL_END
