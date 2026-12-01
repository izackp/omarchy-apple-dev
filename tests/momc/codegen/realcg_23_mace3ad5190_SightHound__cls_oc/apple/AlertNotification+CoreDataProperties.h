//
//  AlertNotification+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "AlertNotification+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface AlertNotification (CoreDataProperties)

+ (NSFetchRequest<AlertNotification *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSDate *createdAt;
@property (nullable, nonatomic, copy) NSNumber *hasSeen;
@property (nullable, nonatomic, copy) NSString *message;
@property (nullable, nonatomic, copy) NSNumber *uid;
@property (nullable, nonatomic, copy) NSString *userInfo_s;
@property (nullable, nonatomic, retain) CameraClipManaged *cameraClip;

@end

NS_ASSUME_NONNULL_END
